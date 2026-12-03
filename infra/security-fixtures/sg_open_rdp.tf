# Synthetic Terraform — open RDP (fixture only).

resource "aws_security_group" "fixture_open_rdp" {
  name = "fixture-open-rdp"

  ingress {
    from_port   = 3389
    to_port     = 3389
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}