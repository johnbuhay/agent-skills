# Alerting on SLOs
Page or ticket on how fast the error budget is burning, checked over a long and a short window.

## Key ideas
Judge an alert rule on precision (alerts that mattered), recall (events that mattered and alerted), detection time and reset time (how long it keeps firing after recovery).

- Burn rate = error ratio / (1 - SLO). Exhaustion time = SLO window / burn rate.
- Budget spent when the alert fires = burn rate x long window / SLO window.
- Detection time = long window x alert burn rate / observed burn rate (errors starting from zero).

## Recommended parameters (30-day window)
| Severity | Long | Short | Burn rate | Budget spent | Exhaustion at that rate |
|---|---|---|---|---|---|
| page | 1h | 5m | 14.4 | 2% | 50h |
| page | 6h | 30m | 6 | 5% | 5d |
| ticket | 1d | 2h | 3 | 10% | 10d |
| ticket | 3d | 6h | 1 | 10% | 30d |

Each row fires only if both windows exceed burn rate x (1 - SLO). The short window is 1/12 of the long one. The workbook's example rules include the 1d/3 row; its summary table lists only the other three.

Error-ratio thresholds:

| SLO | 14.4x | 6x | 3x | 1x |
|---|---|---|---|---|
| 99% | 14.4% | 6% | 3% | 1% |
| 99.9% | 1.44% | 0.6% | 0.3% | 0.1% |
| 99.95% | 0.72% | 0.3% | 0.15% | 0.05% |
| 99.99% | 0.144% | 0.06% | 0.03% | 0.01% |

Check: 14.4 x 1h / 720h = 2%. 6 x 6 / 720 = 5%. 1 x 72 / 720 = 10%. A total outage at 99.9% is burn 1000, so the 14.4 rule fires after 60 min x 14.4 / 1000, about 52 s plus scrape and evaluation delay.

For a 28-day window (672h) the same burn rates spend 2.1%, 5.4% and 10.7%. To keep 2/5/10% exactly use 13.44, 5.6, 2.8 and 0.93 (derived from the formula, not from the sources).

## Approaches that fall short
| Approach | Problem |
|---|---|
| error ratio over threshold, 10 min | poor precision: can fire about 144 times a day while the SLO is met |
| same threshold, 36h window | resets after up to 36h |
| `for:` duration clause | severity does not shorten detection; a brief dip resets the timer, so spiky outages never fire |
| single burn rate | slower burns (35x against a 36x rule) never fire yet exhaust the budget in under a day |
| several burn rates, one window | good, but keeps firing after recovery |

## Low traffic
At 10 requests/hour and 99.9%, one failure is a 10% error ratio (100x burn; the workbook text says 1,000x, which does not match its own numbers) and 13.9% of the monthly budget. Options: synthetic traffic (can mask real failures), group related services that share a failure domain, client retries with backoff and jitter or deferred fallback, a lower SLO (a product decision) or longer windows. Derived: below about 70 requests in an hour a single error trips the 14.4x threshold at 99.9%.

## Extreme targets
- The highest possible burn is 1 / (1 - SLO). At 90% it is 10, so a 14.4 rule can never fire.
- At 99.999% a total outage exhausts 30 days' budget in about 26 s. No alert can defend that; limit blast radius with design and staged rollout (a 1% canary failing stretches it to about 43 minutes).

## At scale
Use the same windows and burn rates everywhere; vary only the SLO per request class. Suppress the lower-severity duplicates when several rows fire.

## Watch out for
- Six-hour alerts may be tickets or pages depending on page load and cover.
- Long windows alone reset slowly (up to 3 days here). The short window fixes most of this, but the 3d/1x ticket row can still take up to about 6h to clear.

## Since publication (not from the sources)
- Generators such as Sloth and Pyrra emit these Prometheus rules from an SLO spec.
- Test the rules with `promtool test rules`, and guard low-traffic ratios with a minimum-request condition, which trades recall for precision.

## Related
[error-budgets](error-budgets.md), [slo](slo.md), [monitoring](monitoring.md), [on-call](on-call.md), [canarying](canarying.md)

## Sources
- https://sre.google/workbook/alerting-on-slos/

_Created using Anthropic Claude._
