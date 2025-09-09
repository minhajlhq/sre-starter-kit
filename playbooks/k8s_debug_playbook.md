# K8s Debug Playbook (One Page)
**Goal:** From symptom to fix in ≤10 minutes.

1) **Symptom intake**: CrashLoopBackOff | Pending | Unreachable | Probe fail
2) **Quick facts**:
   - `kubectl get pods -A`
   - `kubectl describe pod <pod>` (Events!)
   - `kubectl logs <pod> [-c container] [--previous]`
3) **Common causes**:
   - CrashLoopBackOff: bad env/image/command; secrets missing
   - Pending: no nodes, taints, resource limits, PDB blocking
   - Unreachable service: selector mismatch, no endpoints
   - Probe failing: wrong path/port; app not ready
4) **Fix moves**:
   - Edit ConfigMap/Secret/Deployment; resync ArgoCD
   - Add toleration or adjust requests/limits
   - Correct Service selector; verify `kubectl get endpoints`
5) **Validate**:
   - `kubectl rollout status deploy/<name>`
   - `kubectl top pods` / `kubectl top nodes`
   - `curl` from a test pod: `kubectl run -it tmp --image=busybox -- sh`
6) **Prevent**:
   - Pre-commit Kustomize overlays test; probes; HPA; PDB
   - Helm/ArgoCD `helm history` / rollback snapshot
