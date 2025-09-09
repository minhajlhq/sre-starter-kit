# Terraform Drift Checklist
1) `terraform init` / `terraform plan` (read before write)
2) If plan wants to destroy a critical resource:
   - `terraform state show <res>` to confirm identity
   - If resource exists but unmanaged: `terraform import <res> <id>`
   - If module path changed: `terraform state mv <from> <to>`
3) Pin providers: `~> 5.0` for aws; avoid surprise upgrades
4) Remote backend with DynamoDB lock table
5) Use `lifecycle {{ prevent_destroy = true }}` for critical resources
6) Never commit state; rotate credentials; store backend config separately
