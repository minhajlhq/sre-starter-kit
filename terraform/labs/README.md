# Terraform Labs
## Lab 1: Import Unmanaged Resource (S3)
1. Create/identify an existing bucket: `aws s3 mb s3://YOUR_BUCKET`
2. In `main.tf` define the resource:
```hcl
terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}
provider "aws" { region = "us-east-1" }

resource "aws_s3_bucket" "demo" {
  bucket = "YOUR_BUCKET"
}
```
3. `terraform init`
4. `terraform import aws_s3_bucket.demo YOUR_BUCKET`
5. `terraform state show aws_s3_bucket.demo`
6. `terraform plan` (expect **no destroy**)

## Lab 2: Module Refactor (state mv)
- Suppose you moved `aws_s3_bucket.demo` into module `storage`.
- Run: `terraform state mv aws_s3_bucket.demo module.storage.aws_s3_bucket.demo`

## Lab 3: Prevent Accidental Destroy
- Add `lifecycle {{ prevent_destroy = true }}` to critical resources.
- Use `-target` only as a last resort; prefer clean plans + imports.

## Lab 4: Remote State Locking
- Configure S3 backend:
```hcl
terraform {
  backend "s3" {
    bucket = "YOUR_TF_STATE_BUCKET"
    key    = "envs/dev/terraform.tfstate"
    region = "us-east-1"
    dynamodb_table = "YOUR_TF_LOCK_TABLE"
  }
}
```
- Create DynamoDB table with `LockID` (string) as PK for state locks.
