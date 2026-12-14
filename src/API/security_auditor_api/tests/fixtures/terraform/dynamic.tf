resource "aws_s3_bucket" "dynamic" {
  bucket = "dynamic-fixture"
  acl    = var.bucket_acl
  server_side_encryption_configuration {
    rule {
      apply_server_side_encryption_by_default {
        sse_algorithm = "AES256"
      }
    }
  }
}

resource "aws_s3_bucket_public_access_block" "dynamic" {
  bucket            = "dynamic-fixture"
  block_public_acls = var.block_public_acls
}
