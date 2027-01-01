# terraform_data stands in for a real resource so the example needs no provider.
resource "terraform_data" "main" {
  for_each = var.replicas

  input = {
    name     = "${var.name}-${each.key}"
    replicas = each.value
  }
}
