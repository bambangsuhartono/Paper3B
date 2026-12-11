# PRASASTI Implementation Handbook V1.0

**Draft for expert review — not validated.**

Source: Master Research Prompt V1.0 §§13–15; prior proposed protocol. Mapping to final Paper 3A remains open.

## Operating conventions

Sponsor approves scope and final plan. Stage owner is responsible; relevant business, architecture, risk and finance leads are consulted; stakeholders are informed. An independent reviewer checks gates. Reject invalid inputs, log exceptions and return to the owning stage. Maintain immutable record IDs and version history. Governance and requirements management are cross-cutting.

## S01 — Initiation

**Purpose:** Produce planning charter; objective register.

**Preconditions / required inputs:** Corporate strategy and mandate. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Planning charter; objective register; link each record to its source; record decisions and risks.

**Responsible:** Sponsor. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Approve scope, owner and constraints. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S02 — Requirements Identification

**Purpose:** Produce business and it requirements.

**Preconditions / required inputs:** Approved objectives; stakeholder evidence. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Business and IT requirements; link each record to its source; record decisions and risks.

**Responsible:** Business analyst. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Confirm applicability and acceptance criteria. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S03 — Current IS/IT Assessment

**Purpose:** Produce current-state and capability assessment.

**Preconditions / required inputs:** System inventory; requirements. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Current-state and capability assessment; link each record to its source; record decisions and risks.

**Responsible:** IT analyst. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Verify inventory and evidence gaps. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S04 — Target Definition

**Purpose:** Produce target architecture.

**Preconditions / required inputs:** Requirements; baseline. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Target architecture; link each record to its source; record decisions and risks.

**Responsible:** Enterprise architect. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Approve measurable target state. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S05 — Gap Analysis

**Purpose:** Produce gap matrix.

**Preconditions / required inputs:** Current and target states. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Gap matrix; link each record to its source; record decisions and risks.

**Responsible:** Enterprise architect. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Link each gap to evidence and requirement. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S06 — IT Strategy Formulation

**Purpose:** Produce strategy decisions.

**Preconditions / required inputs:** Gaps; objectives; constraints. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Strategy decisions; link each record to its source; record decisions and risks.

**Responsible:** IT strategy lead. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Approve strategic alternatives and rationale. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S07 — Enterprise Architecture Design

**Purpose:** Produce ea blueprint.

**Preconditions / required inputs:** Strategy; requirements; gaps. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate EA blueprint; link each record to its source; record decisions and risks.

**Responsible:** Enterprise architect. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Check interfaces, constraints and exceptions. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S08 — IT Portfolio Development

**Purpose:** Produce application portfolio; initiatives.

**Preconditions / required inputs:** EA blueprint; requirements. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Application portfolio; initiatives; link each record to its source; record decisions and risks.

**Responsible:** Portfolio manager. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Verify benefits and dependencies. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S09 — Governance Integration

**Purpose:** Produce governance mapping; controls.

**Preconditions / required inputs:** Risks; portfolio; architecture. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Governance mapping; controls; link each record to its source; record decisions and risks.

**Responsible:** Governance lead. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Verify mandatory controls and risk ownership. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S10 — Implementation Roadmap

**Purpose:** Produce roadmap.

**Preconditions / required inputs:** Initiatives; controls; dependencies. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Roadmap; link each record to its source; record decisions and risks.

**Responsible:** Program manager. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Verify dependency order and capacity. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S11 — Investment and Performance Measurement

**Purpose:** Produce investment matrix; kpis.

**Preconditions / required inputs:** Roadmap; cost; objectives. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Investment matrix; KPIs; link each record to its source; record decisions and risks.

**Responsible:** Finance and performance lead. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Verify funding and KPI definitions; return to S10 if needed. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## S12 — Validation and Finalization

**Purpose:** Produce integrated it master plan.

**Preconditions / required inputs:** All applicable artifacts. Confirm version, owner and applicability; optional evidence may supplement but not replace required inputs.

**Activities:** Review inputs; document alternatives and assumptions; generate Integrated IT master plan; link each record to its source; record decisions and risks.

**Responsible:** Sponsor. **Accountable:** sponsor or delegated authority. Consult affected domain owners; inform stakeholders.

**Gate / completion:** Independent quality review and approval. Record independent review evidence, approval and exceptions. Missing evidence blocks gate unless authorized exception applies.

**Feedback:** Changed inputs, failed validation or unresolved conflicts return to affected stage; revalidate downstream records.

## Integration rules

AT: transform source records into target records using explicit field mappings; preserve source IDs; reject missing mandatory fields. TR: validate typed directed links, evidence and requirement applicability. PP: normalize criteria before weighting; mandatory obligations and dependencies are hard constraints; escalate infeasible budgets. CA: record conflict, alternatives, authority, rationale and expiry of exceptions. FR: traverse downstream dependencies, mark impacted records stale, revise and reapprove.

## Artifact register

- A01 Operational Reference Model — S01–S12; owner: Research lead; fields: Stage_ID, Purpose, Input, Output, Gate

- A02 Process Architecture — S01–S12; owner: Research lead; fields: Process_ID, Predecessor, Successor, Trigger

- A03 Implementation Guidelines — S01–S12; owner: Research lead; fields: Rule_ID, Condition, Action, Exception

- A04 Business Objective Register — S01; owner: Sponsor; fields: Objective, Measure, Target, Deadline

- A05 Business Requirement Register — S02; owner: Business analyst; fields: Objective_ID, Requirement, Acceptance_criterion, Mandatory

- A06 IS/IT Requirement Register — S02; owner: IT analyst; fields: Business_requirement_ID, Requirement, Acceptance_criterion, Mandatory

- A07 Current IS/IT Assessment — S03; owner: IT analyst; fields: System, Current_state, Evidence, Limitation

- A08 Target Architecture Model — S04; owner: Architect; fields: Requirement_ID, Target_state, Acceptance_criterion

- A09 Gap Analysis Matrix — S05; owner: Architect; fields: Current_ID, Target_ID, Gap, Impact

- A10 Application Portfolio Matrix — S08; owner: Portfolio manager; fields: Requirement_ID, Application, Disposition, Priority

- A11 Enterprise Architecture Blueprint — S07; owner: Architect; fields: Requirement_ID, Component, Interface, Constraint

- A12 Governance Objective Mapping — S09; owner: Governance lead; fields: Requirement_ID, Governance_objective, Rationale

- A13 Capability Assessment Worksheet — S03/S09; owner: Governance lead; fields: Objective_ID, Assessment_method, Observed_level, Evidence

- A14 Risk and Control Register — S03–S12; owner: Risk owner; fields: Risk_ID, Risk, Likelihood, Impact, Control_ID, Control, Residual_risk

- A15 Traceability Matrix — S01–S12; owner: IT analyst; fields: Source_ID, Relation, Target_ID, Evidence

- A16 Decision Register — S01–S12; owner: Decision authority; fields: Rule_ID, Alternatives, Decision, Rationale

- A17 Conflict Resolution Register — S01–S12; owner: Decision authority; fields: Conflict, Affected_IDs, Alternatives, Resolution, Escalation

- A18 IT Initiative Register — S08–S10; owner: Portfolio manager; fields: Requirement_ID, Initiative, Dependency_IDs, Cost, Mandatory

- A19 Investment Prioritization Matrix — S11; owner: Finance lead; fields: Initiative_ID, Business_value, Risk_reduction, Governance_relevance, Dependency_criticality, Cost, Mandatory

- A20 Implementation Roadmap — S10; owner: Program manager; fields: Initiative_ID, Start, Finish, Dependency_IDs, Capacity

- A21 KPI and Performance Measurement Matrix — S11; owner: Performance lead; fields: Initiative_ID, Metric, Unit, Baseline, Target, Frequency

- A22 Integrated IT Master Plan Template — S12; owner: Sponsor; fields: Section, Artifact_IDs, Summary, Approval