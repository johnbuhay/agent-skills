package main

import (
	"os"

	"github.com/johnbuhay/agent-skills/internal/cli"
)

func main() { os.Exit(cli.Run(os.Args[1:], os.Stdout, os.Stderr)) }
