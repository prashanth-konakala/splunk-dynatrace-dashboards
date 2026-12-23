# Splunk alert design

- Alert on symptoms: error-rate and latency SLO burn over 5m/1h windows.
- Every alert links a dashboard + runbook and names the owning service.
- Suppress during known maintenance; auto-resolve when burn returns to normal.
- Review alert precision monthly: page-worthy vs noise; tune or delete noise.
