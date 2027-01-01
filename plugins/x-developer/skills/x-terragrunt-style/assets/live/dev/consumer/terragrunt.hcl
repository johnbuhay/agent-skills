include "root" {
  path = find_in_parent_folders("root.hcl")
}

terraform {
  source = "../../../modules//app"
}

dependency "app" {
  config_path = "../app"

  mock_outputs = {
    name = "mock-name"
  }
  mock_outputs_allowed_terraform_commands = ["validate", "plan"]
}

inputs = {
  name = "consumer-of-${dependency.app.outputs.name}"
}
