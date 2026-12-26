// Package cli implements local marketplace authoring without invoking Claude.
package cli

import (
	"encoding/json"
	"fmt"
	"io"
	"path/filepath"

	"github.com/spf13/cobra"
)

var Version = "0.2.0"

type options struct {
	remoteOptions
	claude, dry, machine, strict, del        bool
	name, owner, email, description, version string
	with                                     []string
	warnings                                 []string
}

func (o *options) dir() string {
	if o.claude {
		return ".claude-plugin"
	}
	return ".agent-plugin"
}

func (o *options) market() string { return filepath.Join(o.dir(), "marketplace.json") }

func (o *options) manifest() string { return filepath.Join(o.dir(), "plugin.json") }

func Run(args []string, out, stderr io.Writer) int {
	o := &options{warnings: []string{}}
	var target string
	root := &cobra.Command{Use: "agent-plugin-marketplace", Short: "Create and maintain a plugin marketplace", Version: Version, SilenceUsage: true, SilenceErrors: true}
	root.SetArgs(args)
	root.SetOut(out)
	root.SetErr(stderr)
	f := root.PersistentFlags()
	f.BoolVar(&o.claude, "claude", false, "Use .claude-plugin manifests")
	f.BoolVar(&o.dry, "dry-run", false, "Preview without writing")
	f.BoolVar(&o.machine, "json", false, "Print structured results")
	code := 2
	add := func(use, short string, check cobra.PositionalArgs, action func(string) error) *cobra.Command {
		c := &cobra.Command{Use: use, Short: short, Args: check, RunE: func(c *cobra.Command, a []string) error {
			code = 1
			target = "."
			if len(a) > 0 {
				target = a[0]
				if c.Name() == "plugin-add" && o.source != "local" {
					target = o.name
					return action(a[0])
				}
			}
			if c.Name() == "plugin-init" && len(a) > 1 {
				if !c.Flags().Changed("with") {
					code = 2
					return fmt.Errorf("use --with to select components")
				}
				o.with = append(o.with, a[1:]...)
			}
			return action(target)
		}}
		root.AddCommand(c)
		return c
	}
	initCmd := add("init [directory]", "Create an empty marketplace", cobra.MaximumNArgs(1), o.initMarket)
	initCmd.Flags().StringVar(&o.name, "name", "", "Marketplace name (directory basename by default)")
	initCmd.Flags().StringVar(&o.owner, "owner", "", "Owner name")
	_ = initCmd.MarkFlagRequired("owner")
	initCmd.Flags().StringVar(&o.email, "email", "", "Owner email")
	plugin := add("plugin-init NAME", "Scaffold plugins/NAME without registering it", cobra.MinimumNArgs(1), o.initPlugin)
	plugin.Flags().StringSliceVar(&o.with, "with", nil, "Comma-separated components: skills,agents,commands,hooks,mcp,lsp,output-styles")
	for _, c := range []*cobra.Command{initCmd, plugin} {
		c.Flags().StringVar(&o.description, "description", "", "Description")
		c.Flags().StringVar(&o.version, "version", "", "Manifest version")
	}
	register := add("plugin-add LOCATION", "Register a local or remote plugin", cobra.ExactArgs(1), o.register)
	o.remoteFlags(register)
	remove := add("plugin-remove NAME", "Unregister a plugin", cobra.ExactArgs(1), o.remove)
	remove.Flags().BoolVar(&o.del, "delete", false, "Also delete an unshared plugins/NAME directory")
	for _, c := range []*cobra.Command{
		add("plugin-validate [directory]", "Check a single plugin", cobra.MaximumNArgs(1), o.checkPlugin),
		add("validate [directory]", "Check the marketplace and every local plugin", cobra.MaximumNArgs(1), o.checkMarket)} {
		c.Flags().BoolVar(&o.strict, "strict", false, "Fail on warnings")
	}
	c, err := root.ExecuteC()
	if err == nil && code == 2 {
		return 0
	}
	if err == nil {
		code = 0
	}
	if o.machine {
		result := map[string]any{"ok": err == nil, "dryRun": o.dry, "warnings": o.warnings, "target": target}
		if c != nil {
			result["command"] = c.Name()
		}
		if err != nil {
			result["error"] = err.Error()
		}
		_ = json.NewEncoder(out).Encode(result)
	} else {
		for _, w := range o.warnings {
			fmt.Fprintln(stderr, "warning:", w)
		}
		if err != nil {
			fmt.Fprintln(stderr, err)
		} else {
			label := "OK"
			if o.dry {
				label = "Dry run"
			}
			fmt.Fprintln(stderr, label, c.Name(), target)
		}
	}
	return code
}
