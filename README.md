# SRE/DevOps Hands‑On Starter Kit (Generated 2025-09-09)
This kit matches your 14‑day plan. Fill in placeholders like `YOUR_GITHUB_URL` and `YOUR_DOMAIN`.

## Quickstart (Day 1–3)
1) **EKS**: `eksctl create cluster --name demo --region us-east-1 --managed --node-type t3.medium --nodes 2`
2) **ArgoCD**:
   ```bash
   kubectl create ns argocd
   helm repo add argo https://argoproj.github.io/argo-helm
   helm install argocd argo/argo-cd -n argocd
   kubectl apply -f k8s/argocd/app-of-apps.yaml
   ```
3) **GitOps**: Point `k8s/argocd/app-of-apps.yaml` to your repo (app-manifests). Commit this folder structure to GitHub.
4) **Canary**: Edit the image tag in `k8s/app-manifests/overlays/dev/rollout.yaml` and sync in ArgoCD.
5) **Observability**:
   ```bash
   kubectl create ns observability
   helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
   helm repo add grafana https://grafana.github.io/helm-charts
   helm repo add open-telemetry https://open-telemetry.github.io/opentelemetry-helm-charts
   helm install kps prometheus-community/kube-prometheus-stack -n observability -f observability/kps-values.yaml
   helm install loki grafana/loki-stack -n observability
   helm install otel open-telemetry/opentelemetry-collector -n observability -f observability/otel-values.yaml
   ```
6) **Dashboards**: Import JSON from `observability/grafana-dashboard-p95.json` into Grafana.

## ALB Controller (if not installed)
Follow AWS docs to install AWS Load Balancer Controller. Then apply `Ingress` in dev overlay.

## Terraform Labs
Open `terraform/labs/README.md` and follow the drills (import, state mv, accidental destroy prevention).

## Python Ops Scripts
See `python/` folder. Run with `python3 script.py --help`.
