package cli

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
	"path/filepath"
	"regexp"
	"strings"

	"go.yaml.in/yaml/v3"
)

var slug = regexp.MustCompile("^[a-z0-9]+(-[a-z0-9]+)*$")

func validName(s string) bool { return slug.MatchString(s) }

// Reserved for official, community and directory sources by Claude Code.
const reserved = " claude-code-marketplace claude-code-plugins claude-plugins-official anthropic-marketplace anthropic-plugins agent-skills anthropic-agent-skills life-sciences knowledge-work-plugins claude-for-legal claude-for-financial-services financial-services-plugins first-party-plugins claude-tag-plugins claude-community claude-plugins-community healthcare anthropic-plugin-directory claude-plugin-directory "

func optional(m object, keys ...string) error {
	for _, k := range keys {
		if _, ok := m[k]; ok && strings.TrimSpace(str(m, k)) == "" {
			return fmt.Errorf("%s must be a nonempty string", k)
		}
	}
	return nil
}

func header(m object) error {
	name := str(m, "name")
	if !validName(name) {
		return fmt.Errorf("invalid marketplace name %q (use lowercase kebab-case)", name)
	}
	if strings.Contains(reserved, " "+name+" ") || strings.HasPrefix(name, "claude-plugins-") || name == "official-claude-plugins" {
		return fmt.Errorf("reserved marketplace name %q", name)
	}
	owner, _ := m["owner"].(object)
	if strings.TrimSpace(str(owner, "name")) == "" {
		return errors.New("owner.name is required")
	}
	if err := optional(owner, "email", "url"); err != nil {
		return err
	}
	if v, ok := m["metadata"]; ok {
		meta, ok := v.(object)
		if !ok {
			return errors.New("metadata must be an object")
		}
		if _, ok := meta["pluginRoot"]; ok {
			return errors.New("metadata.pluginRoot is unsupported, use explicit ./ paths")
		}
		if err := optional(meta, "description", "version"); err != nil {
			return err
		}
	}
	entries, ok := m["plugins"].([]any)
	if !ok {
		return errors.New("plugins must be an array")
	}
	names, sources := map[string]bool{}, map[string]bool{}
	for i, v := range entries {
		e, _ := v.(object)
		n := str(e, "name")
		if !validName(n) {
			return fmt.Errorf("plugins[%d]: invalid name", i)
		}
		if names[n] {
			return fmt.Errorf("duplicate plugin name %q", n)
		}
		names[n] = true
		if strict, exists := e["strict"]; exists {
			if _, ok := strict.(bool); !ok {
				return fmt.Errorf("%s: strict must be boolean", n)
			}
		}
		if err := optional(e, "description", "version"); err != nil {
			return fmt.Errorf("%s: %w", n, err)
		}
		if remote, ok := e["source"].(object); ok {
			key, err := remoteKey(remote)
			if err != nil {
				return fmt.Errorf("%s: %w", n, err)
			}
			if key != "" && sources[key] {
				return fmt.Errorf("%s: duplicate remote plugin source", n)
			}
			if key != "" {
				sources[key] = true
			}
			continue
		}
		s := str(e, "source")
		p := strings.TrimPrefix(s, "./")
		if p == "." || !strings.HasPrefix(s, "./") || !fs.ValidPath(p) || strings.Contains(p, "\\") || !filepath.IsLocal(p) {
			return fmt.Errorf("%s: unsafe or invalid local source %q", n, s)
		}
		if sources[s] {
			return fmt.Errorf("duplicate plugin source %q", s)
		}
		sources[s] = true
	}
	return nil
}

func (o *options) finish(err error) error {
	if o.strict && len(o.warnings) > 0 {
		return errors.Join(err, errors.New("strict validation failed on warnings"))
	}
	return err
}

func (o *options) checkPlugin(path string) error {
	r, err := os.OpenRoot(path)
	if err != nil {
		return err
	}
	defer r.Close()
	_, err = o.inspect(r, ".")
	return o.finish(err)
}

func (o *options) inspect(root *os.Root, path string) (object, error) {
	for d := path; d != "."; d = filepath.Dir(d) {
		if err := realDir(root, d); err != nil {
			return nil, err
		}
	}
	r, err := root.OpenRoot(path)
	if err != nil {
		return nil, err
	}
	defer r.Close()
	m, err := read(r, o.manifest())
	if err != nil {
		return nil, err
	}
	if !validName(str(m, "name")) {
		return nil, errors.New("invalid plugin name")
	}
	if err := optional(m, "description", "version", "homepage", "repository", "license"); err != nil {
		return nil, err
	}
	if err := components(r, m); err != nil {
		return nil, err
	}
	if str(m, "description") == "" {
		o.warnings = append(o.warnings, str(m, "name")+": missing description")
	}
	for _, d := range []string{"skills", "agents", "commands", "hooks", "output-styles"} {
		if err := realDir(r, d); errors.Is(err, fs.ErrNotExist) {
			continue
		} else if err != nil {
			return nil, err
		}
		if d != "skills" {
			continue
		}
		dirs, err := fs.ReadDir(r.FS(), d)
		if err != nil {
			return nil, err
		}
		for _, item := range dirs {
			if strings.HasPrefix(item.Name(), ".") {
				continue
			}
			if !item.IsDir() {
				return nil, fmt.Errorf("expected skill directory skills/%s", item.Name())
			}
			file := "skills/" + item.Name() + "/SKILL.md"
			data, err := r.ReadFile(file)
			if err != nil {
				return nil, err
			}
			if err := skill(data); err != nil {
				return nil, fmt.Errorf("%s: %w", file, err)
			}
		}
	}
	for _, file := range []string{"hooks/hooks.json", ".mcp.json", ".lsp.json"} {
		if _, err := read(r, file); err != nil && !errors.Is(err, fs.ErrNotExist) {
			return nil, err
		}
	}
	return m, nil
}

func skill(data []byte) error {
	lines := strings.Split(strings.ReplaceAll(string(data), "\r\n", "\n"), "\n")
	if lines[0] == "---" {
		for i := 1; i < len(lines); i++ {
			if lines[i] != "---" {
				continue
			}
			var meta object
			if err := yaml.Unmarshal([]byte(strings.Join(lines[1:i], "\n")), &meta); err != nil {
				return err
			}
			if !validName(str(meta, "name")) || strings.TrimSpace(str(meta, "description")) == "" {
				return errors.New("expected frontmatter name and description")
			}
			return nil
		}
	}
	return errors.New("missing YAML frontmatter")
}

func (o *options) checkMarket(path string) error {
	r, err := os.OpenRoot(path)
	if err != nil {
		return err
	}
	defer r.Close()
	m, err := read(r, o.market())
	if err != nil {
		return err
	}
	if err := header(m); err != nil {
		return err
	}
	if err := realDir(r, "plugins"); err != nil {
		return err
	}
	local := map[string]object{}
	var problems []error
	inspect := func(p string, e object) {
		plugin, err := o.inspect(r, p)
		if err != nil {
			problems = append(problems, fmt.Errorf("%s: %w", p, err))
			return
		}
		if e == nil {
			return
		}
		for _, k := range []string{"name", "version", "description"} {
			if str(e, k) != "" && str(plugin, k) != "" && str(e, k) != str(plugin, k) {
				msg := p + ": " + k + " differs from marketplace entry"
				if k == "name" {
					problems = append(problems, errors.New(msg))
				} else {
					o.warnings = append(o.warnings, msg)
				}
			}
		}
	}
	for _, v := range m["plugins"].([]any) {
		e := v.(object)
		p := strings.TrimPrefix(str(e, "source"), "./")
		if p == "" {
			if str(e["source"].(object), "source") == "command" {
				o.warnings = append(o.warnings, str(e, "name")+": command source not inspected")
			}
			continue
		}
		local[p] = e
		inspect(p, e)
	}
	dirs, err := fs.ReadDir(r.FS(), "plugins")
	if err != nil {
		return err
	}
	for _, d := range dirs {
		if strings.HasPrefix(d.Name(), ".") {
			continue
		}
		p := "plugins/" + d.Name()
		if local[p] != nil {
			continue
		}
		if d.Type()&fs.ModeSymlink != 0 {
			problems = append(problems, fmt.Errorf("%s: symlink", p))
			continue
		}
		if !d.IsDir() {
			continue
		}
		group := false
		for source := range local {
			if strings.HasPrefix(source, p+"/") {
				group = true
				break
			}
		}
		if group {
			continue
		}
		o.warnings = append(o.warnings, p+": unregistered plugin")
		inspect(p, nil)
	}
	return o.finish(errors.Join(problems...))
}

// Explicit component paths are relative to the plugin, even in a marketplace.
func components(r *os.Root, m object) error {
	if v, ok := m["author"]; ok {
		author, _ := v.(object)
		if strings.TrimSpace(str(author, "name")) == "" {
			return errors.New("author.name is required")
		}
		if err := optional(author, "email", "url"); err != nil {
			return err
		}
	}
	if v, ok := m["keywords"]; ok {
		list, ok := v.([]any)
		if !ok {
			return errors.New("keywords must be an array")
		}
		for _, item := range list {
			if _, ok := item.(string); !ok {
				return errors.New("keywords must be strings")
			}
		}
	}
	for _, key := range []string{"skills", "agents", "commands", "outputStyles", "hooks", "mcpServers", "lspServers"} {
		v, ok := m[key]
		if !ok {
			continue
		}
		items, ok := v.([]any)
		if !ok {
			items = []any{v}
		}
		for _, item := range items {
			if _, ok := item.(object); ok && (key == "hooks" || key == "mcpServers" || key == "lspServers") {
				continue
			}
			path, ok := item.(string)
			if !ok || !strings.HasPrefix(path, "./") || !filepath.IsLocal(path) {
				return fmt.Errorf("%s: expected a plugin-relative ./ path", key)
			}
			if _, err := r.Stat(path); err != nil {
				return fmt.Errorf("%s: %w", key, err)
			}
		}
	}
	return nil
}
