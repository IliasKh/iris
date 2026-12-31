resource "terraform_data" "k3d" {
  provisioner "local-exec" {
    command = "k3d cluster create iris -p 8090:80@loadbalancer --wait"
  }
  provisioner "local-exec" {
    when    = destroy
    command = "k3d cluster delete iris"
  }
}

