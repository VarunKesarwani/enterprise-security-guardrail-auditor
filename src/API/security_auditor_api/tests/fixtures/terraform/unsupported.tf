resource "aws_instance" "unassessed" {
  ami           = "ami-fixture"
  instance_type = "t3.micro"
}
