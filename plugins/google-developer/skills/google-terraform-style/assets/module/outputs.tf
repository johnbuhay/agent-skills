output "names" {
  description = "Instance names by zone."
  value       = { for zone, item in terraform_data.main : zone => item.output.name }
}
