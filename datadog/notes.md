# Datadog notes

- Golden signals per service: latency, traffic, errors, saturation.
- APM traces correlated with logs via trace IDs; OpenTelemetry
  instrumentation being adopted now for vendor-neutral signals.
- Monitors: multi-window burn-rate for SLOs, anomaly monitors for traffic.
- Tag everything (service, env, version) for cost and ownership views.
