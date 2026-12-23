# SLO worked example

SLI: proportion of successful, fast-enough user requests.
SLO: 99.9% over 30 days => error budget 0.1% (~43 minutes of full outage
equivalent, or proportionally more partial degradation).
99.99% => ~4m19s per 30 days - only promise it if the architecture and
on-call model can truly deliver it.

Burn-rate alerts: page at 14.4x burn over 1h (fast burn), ticket at 3x
over 24h (slow burn). Budget exhausted => reliability work before features.
