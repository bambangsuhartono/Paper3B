# S2. Implemented integration mechanisms

The following describes the frozen prototype (`../PRASASTI_Engine_V1/engine.py`), not a claim that every planned mechanism is implemented.

| Mechanism | Executable behavior | Limit |
|---|---|---|
| Artifact transformation | Subtract target from current using `gap()`; recovery time 12 − 4 = 8 hours | Direction only appropriate for lower-is-better metrics; no full schema transformation |
| Traceability | Count requirements whose expected typed links are all present; divide by applicable requirements | Structural checks only, not semantic correctness |
| Priority propagation | Identify connected initiatives for review with `priority_review()`; `portfolio()` enumerates feasible subsets, maximizes optional value, then minimizes cost | No numerical priority propagation; cyclic dependencies can pass portfolio validation |
| Conflict arbitration | Reject forbidden requests, propose permitted alternative or escalate | Final decision remains with authority |
| Feedback and reassessment | Shift dependent task start to at least the previous task end plus one; keep duration | Simplified schedule model; no resource leveling |

For all percentages use count divided by total; no denominator-zero score.
