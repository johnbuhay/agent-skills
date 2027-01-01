variable "name" {
  type        = string
  description = "Name to record."
}

resource "terraform_data" "main" {
  input = var.name
}

output "name" {
  description = "Recorded name."
  value       = terraform_data.main.output
}
