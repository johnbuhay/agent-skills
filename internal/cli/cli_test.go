package cli

import (
	"bytes"
	"encoding/json"
	"os"
	"os/exec"
	"strings"
	"testing"
)

func invoke(t *testing.T, want int, args ...string) string {
	t.Helper()
	var stdout, stderr bytes.Buffer
	code := Run(args, &stdout, &stderr)
	if code != want {
		t.Fatalf("%v returned %d, want %d: %s %s", args, code, want, stdout.String(), stderr.String())
	}
	return stdout.String() + stderr.String()
}

func write(t *testing.T, file, data string) {
	t.Helper()
	if err := os.WriteFile(file, []byte(data), 0644); err != nil {
		t.Fatal(err)
	}
}

func contents(t *testing.T, file string) string {
	t.Helper()
	b, err := os.ReadFile(file)
	if err != nil {
		t.Fatal(err)
	}
	return string(b)
}

func TestWorkflow(t *testing.T) {
	for _, mode := range []string{"agent", "claude"} {
		t.Run(mode, func(t *testing.T) {
			t.Chdir(t.TempDir())
			run := func(want int, args ...string) string {
				t.Helper()
				if mode == "claude" {
					args = append([]string{"--claude"}, args...)
				}
				return invoke(t, want, args...)
			}
			file := "." + mode + "-plugin/marketplace.json"
			run(0, "init", "--owner", "Team", "--name", "demo", "--version", "1.0.0")
			run(1, "init", "--owner", "Team", "--name", "demo")
			before := contents(t, file)
			run(0, "plugin-init", "sample", "--with", "skills,agents,commands,hooks,mcp,lsp,output-styles", "--description", "Test")
			run(1, "plugin-init", "sample")
			run(0, "plugin-validate", "plugins/sample", "--strict")
			run(1, "validate", "--strict")
			run(0, "plugin-add", "plugins/sample", "--dry-run")
			if contents(t, file) != before {
				t.Fatal("unexpected registration")
			}
			run(0, "plugin-add", "./plugins/sample")
			run(1, "plugin-add", "plugins/sample")
			result := run(0, "validate", "--strict", "--json")
			if !json.Valid([]byte(result)) {
				t.Fatal(result)
			}
			run(0, "plugin-remove", "sample")
			run(0, "plugin-validate", "plugins/sample")
			run(0, "plugin-add", "plugins/sample")
			run(0, "plugin-remove", "sample", "--delete", "--dry-run")
			run(0, "validate", "--strict")
			run(0, "plugin-remove", "sample", "--delete")
			if _, err := os.Stat("plugins/sample"); !os.IsNotExist(err) {
				t.Fatal("plugin remains")
			}
			run(0, "validate", "--strict")
		})
	}
}

func TestSafety(t *testing.T) {
	t.Chdir(t.TempDir())
	invoke(t, 2, "init")
	invoke(t, 1, "init", "--owner", "Team", "--name", "agent-skills")
	invoke(t, 0, "init", "--owner", "Team", "--name", "demo", "--dry-run")
	invoke(t, 1, "plugin-init", "../outside")
	invoke(t, 1, "plugin-init", "sample", "--with", "unknown")
	if files, _ := os.ReadDir("."); len(files) != 0 {
		t.Fatal(files)
	}
	invoke(t, 0, "init", "--owner", "Team", "--name", "demo")
	invoke(t, 1, "plugin-add", "https://example.com/plugin")
	invoke(t, 1, "plugin-add", "../outside")
	invoke(t, 0, "plugin-init", "sample")
	invoke(t, 0, "plugin-add", "plugins/sample")
	if err := os.Rename("plugins/sample", "saved"); err != nil {
		t.Fatal(err)
	}
	invoke(t, 1, "validate")
	if err := os.Symlink("../saved", "plugins/sample"); err != nil {
		t.Fatal(err)
	}
	invoke(t, 1, "plugin-remove", "sample", "--delete")
	invoke(t, 0, "plugin-validate", "saved")
}

func TestPreserve(t *testing.T) {
	t.Chdir(t.TempDir())
	invoke(t, 0, "init", "--name", "demo", "--owner", "Team")
	file := ".agent-plugin/marketplace.json"
	write(t, file, `{"name":"demo","owner":{"name":"T"},"x":9007199254740993,"plugins":[{"name":"external","source":{"source":"github","repo":"org/repo"}}]}`)
	invoke(t, 0, "plugin-init", "sample")
	invoke(t, 0, "plugin-add", "plugins/sample")
	invoke(t, 0, "plugin-remove", "sample")
	for _, s := range []string{"9007199254740993", "org/repo"} {
		if !strings.Contains(contents(t, file), s) {
			t.Fatal(s)
		}
	}
	for _, s := range []string{"null", "{} {}", "{", `{"name":"demo","owner":{"name":"T"},"plugins":[{"name":"bad","source":"./../bad"}]}`} {
		write(t, file, s)
		invoke(t, 1, "plugin-add", "plugins/sample")
		if contents(t, file) != s {
			t.Fatal("invalid manifest modified")
		}
	}
}

func TestSkill(t *testing.T) {
	t.Chdir(t.TempDir())
	invoke(t, 0, "plugin-init", "sample", "--with", "skills", "--description", "Example")
	dir := "plugins/sample/skills/test"
	if err := os.Mkdir(dir, 0755); err != nil {
		t.Fatal(err)
	}
	write(t, dir+"/SKILL.md", "---\nname: test\n---")
	invoke(t, 1, "plugin-validate", "plugins/sample")
	write(t, dir+"/SKILL.md", "---\nname: test\ndescription: Example\n---\nBody")
	invoke(t, 0, "plugin-validate", "plugins/sample", "--strict")
}

func TestComponents(t *testing.T) {
	t.Chdir(t.TempDir())
	invoke(t, 0, "plugin-init", "demo", "--with", "skills", "agents")
	file := "plugins/demo/.agent-plugin/plugin.json"
	for _, value := range []string{`"skills":"./missing"`, `"keywords":[1]`, `"author":"me"`, `"agents":"./../outside"`} {
		write(t, file, `{"name":"demo",`+value+"}")
		invoke(t, 1, "plugin-validate", "plugins/demo")
	}
}

// Opt in because the external CLI can read the developer's Claude settings.
func TestClaudeCompatibility(t *testing.T) {
	if os.Getenv("TEST_CLAUDE") != "1" {
		t.Skip("set TEST_CLAUDE=1 with claude on PATH")
	}
	t.Chdir(t.TempDir())
	invoke(t, 0, "--claude", "init", "--owner", "Team", "--name", "team-tools")
	invoke(t, 0, "--claude", "plugin-init", "sample", "--description", "Sample plugin", "--version", "1.0.0")
	invoke(t, 0, "--claude", "plugin-add", "plugins/sample")
	addRemotes(t, "--claude")
	invoke(t, 0, "--claude", "validate", "--strict")
	for _, path := range []string{"plugins/sample", "."} {
		output, err := exec.Command("claude", "plugin", "validate", path).CombinedOutput()
		if err != nil {
			t.Fatalf("%s: %v: %s", path, err, output)
		}
	}
}
