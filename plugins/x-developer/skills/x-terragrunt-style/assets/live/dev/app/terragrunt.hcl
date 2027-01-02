include "root" {
  path = find_in_parent_folders("root.hcl")
}

locals {
  env = read_terragrunt_config(find_in_parent_folders("env.hcl")).locals
}

# Real units use a pinned remote source: git::<url>//app?ref=v1.2.0
terraform {
  source = "../../../modules//app"
}

inputs = {
  name = "app-${local.env.environment}"
}
