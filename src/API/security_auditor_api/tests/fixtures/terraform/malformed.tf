resource "aws_security_group" "broken" {
  ingress {
    from_port = 22
    to_port =
  }
}
