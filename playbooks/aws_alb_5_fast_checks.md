# AWS ALB: 5 Fast Checks
**Goal:** Turn 502/504 into 200 OK in ≤15 minutes.

1) **Target health**: ALB target group -> Unhealthy reason; correct **healthcheck path**
2) **Ports**: Service targetPort vs containerPort vs target group port
3) **Security**: SG inbound from ALB; NACL allows traffic both ways
4) **Registration**: Targets registered in expected AZs; IP target-type correct
5) **App health**: App responds at `/health` (200), not redirect/HTML
**Proof**: `curl -v` to ALB DNS, show healthy targets, screenshots of green
