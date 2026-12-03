# Synthetic Terraform — missing encryption and public ACL (fixture only).

resource "aws_s3_bucket" "fixture_public_unencrypted" {
  bucket = "multi-language-fixture-unencrypted-public"
  acl    = "public-read"
}

# Intentionally no aws_s3_bucket_server_side_encryption_configuration block.