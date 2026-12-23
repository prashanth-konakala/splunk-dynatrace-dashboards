# Splunk & Dynatrace Dashboards

Practical observability examples from how I run production platforms:
Splunk for logs/events and correlation, Dynatrace for APM/infrastructure/
RUM, Datadog for metrics/APM, Apica for synthetic checks, and
OpenTelemetry instrumentation being adopted now.

In simple words: dashboards answer "are users okay, and if not, where is
it breaking?" Alerts should page on user impact (SLO burn), not on every
CPU spike.

## Contents

- `splunk/queries/` - SPL queries: error rate, latency, top errors,
  deployment markers, anomaly-style deviation checks
- `splunk/alerts.md` - alert design and SLO burn-rate alerting
- `dynatrace/dashboards/` - dashboard JSON examples (service health, SLO)
- `dynatrace/alerts.md` - problem/alerting notes
- `datadog/notes.md` - Datadog monitor/dashboard notes
- `docs/slo.md` - SLI/SLO/error-budget worked example
- `python/validate_dashboards.py` - validates JSON + SPL files in CI
- `tests/` - unit tests for the validator

Generic, public-safe examples. No employer-internal data or dashboards.
