package cli

import (
	"errors"
	"fmt"
	"io/fs"
	"net"
	"net/url"
	"regexp"
	"strings"

	"github.com/spf13/cobra"
)

type remoteOptions struct {
	source, ref, sha, subdir, registry, packageVersion, digest string
}

func (o *options) remoteFlags(c *cobra.Command) {
	f := c.Flags()
	f.StringVar(&o.source, "source", "local", "Source type: local, github, url, git-subdir, npm, archive")
	f.StringVar(&o.name, "name", "", "Plugin name (required for remote sources)")
	f.StringVar(&o.description, "description", "", "Remote plugin description")
	f.StringVar(&o.ref, "ref", "", "Git branch or tag")
	f.StringVar(&o.sha, "sha", "", "Full lowercase Git commit SHA")
	f.StringVar(&o.subdir, "path", "", "Plugin directory within a git-subdir source")
	f.StringVar(&o.packageVersion, "version", "", "npm package version")
	f.StringVar(&o.registry, "registry", "", "HTTPS npm registry")
	f.StringVar(&o.digest, "sha256", "", "Archive SHA-256 digest")
}

func (o remoteOptions) fields() object {
	m := object{}
	for k, v := range map[string]string{"ref": o.ref, "sha": o.sha, "path": o.subdir, "version": o.packageVersion, "registry": o.registry, "sha256": o.digest} {
		if v != "" {
			m[k] = v
		}
	}
	return m
}

var locationField = map[string]string{"github": "repo", "url": "url", "git-subdir": "url", "npm": "package", "archive": "url"}

func (o *options) remoteEntry(location string) (object, error) {
	field, ok := locationField[o.source]
	if !ok {
		return nil, errors.New("unsupported --source (see plugin-add --help)")
	}
	if !validName(o.name) {
		return nil, errors.New("remote plugins require a kebab-case --name")
	}
	m := o.fields()
	m["source"] = o.source
	m[field] = location
	entry := object{"name": o.name, "source": m}
	if o.description != "" {
		entry["description"] = o.description
	}
	return entry, nil
}

var (
	githubRepo = regexp.MustCompile(`^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+$`)
	sshRepo    = regexp.MustCompile(`^git@[A-Za-z0-9.-]+:[A-Za-z0-9_.-][A-Za-z0-9_./-]*$`)
	gitSHA     = regexp.MustCompile(`^[a-f0-9]{40}$`)
	archiveSHA = regexp.MustCompile(`^[a-fA-F0-9]{64}$`)
	npmName    = regexp.MustCompile(`^(@[a-z0-9][a-z0-9._-]*/)?[a-z0-9][a-z0-9._-]*(@[A-Za-z0-9~^*][A-Za-z0-9.*+~-]*)?$`)
)

func httpsURL(s string, archive bool) bool {
	u, err := url.Parse(s)
	if err != nil || u.Scheme != "https" || u.Hostname() == "" || u.User != nil || u.RawQuery != "" || u.Fragment != "" || strings.ContainsAny(s, " \t\r\n") {
		return false
	}
	if archive {
		host := strings.TrimSuffix(strings.ToLower(u.Hostname()), ".")
		ip := net.ParseIP(host)
		if host == "localhost" || strings.HasSuffix(host, ".localhost") || host == "metadata.google.internal" || ip.IsLoopback() || ip.IsLinkLocalUnicast() || ip.IsUnspecified() {
			return false
		}
	}
	return true
}

// remoteKey validates both new and hand-written entries without contacting hosts.
// Revisions are pins, not distinct plugin locations.
func remoteKey(m object) (string, error) {
	kind := str(m, "source")
	// Preserve existing command sources without running them.
	if kind == "command" {
		return "", nil
	}
	field, ok := locationField[kind]
	if !ok {
		return "", errors.New("unknown remote source type")
	}
	loc := str(m, field)
	allowed := map[string]bool{field: true, "source": true}
	switch kind {
	case "github", "url", "git-subdir":
		allowed["sha"] = true
		allowed["ref"] = true
		github := githubRepo.MatchString(loc) && fs.ValidPath(loc)
		if kind == "github" && !github {
			return "", errors.New("expected GitHub owner/repo")
		}
		if kind == "url" || kind == "git-subdir" && !github {
			if !sshRepo.MatchString(loc) && (!httpsURL(loc, false) || !strings.Contains(strings.TrimPrefix(loc, "https://"), "/") || strings.HasSuffix(loc, "/")) {
				return "", errors.New("expected an HTTPS or git@ repository URL")
			}
		}
		if sha := str(m, "sha"); sha != "" && !gitSHA.MatchString(sha) {
			return "", errors.New("expected 40 lowercase hex characters for sha")
		}
		if ref := str(m, "ref"); ref != "" && !validRef(ref) {
			return "", errors.New("invalid git ref")
		}
		if kind == "git-subdir" {
			allowed["path"] = true
			p := str(m, "path")
			if !fs.ValidPath(p) || p == "." || strings.ContainsAny(p, "\\\x00") {
				return "", errors.New("git-subdir requires a relative path without dot segments")
			}
		}
		if github {
			loc = strings.ToLower(loc)
		}
	case "npm":
		allowed["registry"] = true
		allowed["version"] = true
		if !npmName.MatchString(loc) && !httpsURL(loc, false) {
			return "", errors.New("invalid npm package")
		}
		if i := strings.LastIndex(loc, "@"); i > 0 && npmName.MatchString(loc) {
			if str(m, "version") != "" {
				return "", errors.New("specify the npm version only once")
			}
			loc = loc[:i]
		}
		if version := str(m, "version"); version != "" && (!npmName.MatchString("pkg@"+version) || !npmName.MatchString(loc)) {
			return "", errors.New("invalid npm version or tarball version override")
		}
		if registry := str(m, "registry"); registry != "" && !httpsURL(registry, false) {
			return "", errors.New("expected an HTTPS registry")
		}
	case "archive":
		allowed["sha256"] = true
		if !httpsURL(loc, true) {
			return "", errors.New("expected an HTTPS archive URL")
		}
		if digest := str(m, "sha256"); digest != "" && !archiveSHA.MatchString(digest) {
			return "", errors.New("expected 64 hex characters for sha256")
		}
	}
	for _, key := range []string{"repo", "url", "package", "ref", "sha", "path", "registry", "version", "sha256"} {
		if _, ok := m[key]; !ok {
			continue
		}
		if !allowed[key] {
			return "", fmt.Errorf("%s is not valid for %s", key, kind)
		}
		if err := optional(m, key); err != nil {
			return "", err
		}
	}
	return kind + "\x00" + loc + "\x00" + str(m, "path") + "\x00" + str(m, "registry"), nil
}

func validRef(ref string) bool {
	if ref == "@" || strings.HasPrefix(ref, "-") || strings.HasSuffix(ref, ".") || strings.ContainsAny(ref, " ~^:?*[\\") || strings.Contains(ref, "..") || strings.Contains(ref, "@{") {
		return false
	}
	for _, c := range ref {
		if c < 32 || c == 127 {
			return false
		}
	}
	for _, part := range strings.Split(ref, "/") {
		if part == "" || strings.HasPrefix(part, ".") || strings.HasSuffix(part, ".lock") {
			return false
		}
	}
	return true
}
