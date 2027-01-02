variable "name" {
  type        = string
  description = "Name of the service. No default: it differs per caller."
}

variable "replicas" {
  type        = map(number)
  description = "Replica count by zone."
  default     = {}

  validation {
    condition     = alltrue([for n in values(var.replicas) : n >= 0])
    error_message = "Replica counts must be zero or more."
  }
}
