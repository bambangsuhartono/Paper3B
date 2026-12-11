# S5. Detailed computational results

Reproduced from the unchanged V2 evidence archive. Both CSVs matched the earlier files byte for byte after execution.

| Test family | Cases | Met expectation | Did not meet |
| --- | --- | --- | --- |
| Original regression suite | 27 | 27 | 0 |
| Single-link deletion | 11 | 11 | 0 |
| Integer budget sweep | 851 | 851 | 0 |
| Roadmap delay sweep | 13 | 13 | 0 |
| Metric combinations | 27 | 27 | 0 |
| Robustness probes | 4 | 0 | 4 |
| Total | 933 | 929 | 4 |

## Budget thresholds (expected choices, not an exhaustive audit of observed portfolio identities)
| Budget (million IDR) | Expected maximum discretionary value | Expected feasible choice |
| --- | --- | --- |
| 0–199 | Infeasible | Escalate |
| 200–299 | 0 | Security |
| 300–449 | 60 | Security + analytics |
| 450–549 | 90 | Security + CRM |
| 550–749 | 150 | Security + CRM + analytics |
| 750–849 | 170 | Security + CRM + ERP |
| 850 | 230 | All four |

## Negative findings
| Probe | Expected | Observed | Implication |
| --- | --- | --- | --- |
| Portfolio cycle | ValueError | Feasible selection | Dependency ordering not guaranteed |
| Duplicate inapplicable requirement | ValueError | Undefined coverage | Uniqueness check bypassed |
| Empty identifier | Validation error | No error | Malformed identity accepted |
| Whitespace evidence | Validation error | No error | Weak evidence syntax check |

Pass rate = 929 / 933 × 100 = 99.57%; failure rate = 4 / 933 × 100 = 0.43%. The budget sweep represents 851 / 933 = 91.21% of all tests. The pooled percentage is descriptive only.
