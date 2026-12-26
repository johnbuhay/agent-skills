package cli

import (
	"encoding/json"
	"strings"
	"testing"
)

func addRemotes(t *testing.T, flags ...string) {
	t.Helper()
	for _, args := range [][]string{
		{"github", "org/example", "--name", "example", "--ref", "main", "--sha", strings.Repeat("a", 40)},
		{"url", "https://git.example.org/team/plugin.git", "--name", "tool"},
		{"git-subdir", "org/mono", "--name", "docs", "--path", "plugins/docs", "--ref", "v1"},
		{"npm", "@org/plugin", "--name", "package", "--version", "1.2.3", "--registry", "https://registry.example.org"},
		{"archive", "https://example.org/plugin.zip", "--name", "bundle", "--sha256", strings.Repeat("b", 64)},
	} {
		invoke(t, 0, append(append([]string{"plugin-add", "--source"}, args...), flags...)...)
	}
}

func TestRemoteCatalog(t *testing.T) {
	t.Chdir(t.TempDir())
	invoke(t, 0, "init", "--name", "demo", "--owner", "Team")
	const file = ".agent-plugin/marketplace.json"
	initial := contents(t, file)
	invoke(t, 0, "plugin-add", "--source", "github", "org/example", "--name", "example", "--dry-run")
	if contents(t, file) != initial {
		t.Fatal("dry run edited manifest")
	}
	addRemotes(t)
	invoke(t, 0, "validate", "--strict")
	var m struct {
		Plugins []struct{ Source map[string]string }
	}
	if err := json.Unmarshal([]byte(contents(t, file)), &m); err != nil {
		t.Fatal(err)
	}
	if len(m.Plugins) != 5 || m.Plugins[0].Source["repo"] != "org/example" || m.Plugins[1].Source["url"] != "https://git.example.org/team/plugin.git" || m.Plugins[2].Source["path"] != "plugins/docs" || m.Plugins[3].Source["version"] != "1.2.3" || m.Plugins[4].Source["sha256"] != strings.Repeat("b", 64) {
		t.Fatal(m)
	}
	before := contents(t, file)
	invoke(t, 1, "plugin-add", "--source", "github", "Org/Example", "--name", "alias")
	invoke(t, 1, "plugin-remove", "example", "--delete")
	if contents(t, file) != before {
		t.Fatal("failed edit changed manifest")
	}
	invoke(t, 0, "plugin-remove", "example")
	invoke(t, 0, "plugin-add", "--source", "url", "git@git.example.org:org/repo.git", "--name", "example")
	invoke(t, 0, "plugin-add", "--source", "git-subdir", "org/mono", "--name", "other", "--path", "plugins/other")
	invoke(t, 0, "validate", "--strict")
	write(t, file, strings.Replace(contents(t, file), "plugins/other", "../outside", 1))
	invoke(t, 1, "validate")
}

func TestRejectRemote(t *testing.T) {
	t.Chdir(t.TempDir())
	invoke(t, 0, "init", "--name", "demo", "--owner", "Team")
	invoke(t, 1, "plugin-add", "--source", "github", "org/example")
	for _, args := range [][]string{
		{"github", "../repo"}, {"github", "org/repo", "--sha", "short"}, {"github", "org/repo", "--ref", "--help"},
		{"git-subdir", "org/repo"}, {"git-subdir", "org/repo", "--path", "../private"},
		{"url", "https://user:secret@host/repo"}, {"url", "file:///tmp/repo"},
		{"archive", "http://example.org/plugin.zip"}, {"archive", "https://127.0.0.1/a.zip"},
		{"archive", "https://example.org/a.zip", "--sha256", "bad"},
		{"npm", "../dir"}, {"npm", "pkg", "--ref", "main"}, {"npm", "pkg", "--registry", "http://npm.example.org"},
		{"command", "echo"}, {"local", "plugins/test"},
	} {
		got := invoke(t, 1, append([]string{"plugin-add", "--json", "--name", "example", "--source"}, args...)...)
		if strings.Contains(got, "secret") {
			t.Fatal("credential in output")
		}
	}
}
