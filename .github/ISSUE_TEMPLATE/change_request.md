---
name: Change Request (CR)
about: Raise one maintenance change request (CR-01 to CR-04). Copy your CR row from Part A, Section A2.
title: "[CR-0X] Category – Short description"
labels: []
assignees: []
---

<!--
Requester: copy your CR row from Part A (A2) into Sections 1–7. Do not change the wording.
Do not add labels or tick the approval checklist yourself. A non-requester approves before any branch is created (A4.3).
-->

## 1. CR ID

CR-0X

## 2. Category

<!-- Keep one: Corrective / Adaptive / Perfective / Preventive -->

## 3. Problem / requested change and scope

- **Problem:**
- **Change:**
- **In:**
- **Out:**

## 4. Real artefact(s) affected

- File: `97281_97337_97519_97650.py`
- Method(s) / lines:

## 5. Expected outcome

-

## 6. Acceptance condition

-

## 7. Classification rationale

-

## 8. Planned trace (A4.2 naming)

| Item | Convention |
|---|---|
| Branch | `change/CR-0X-short-description` |
| Commit | `<type>(CR-0X): short message (#<issue no.>)` |
| Pull request | `CR-0X: message` + `Closes #<issue no.>` |
| Dummy code comment | `# SIMULATED CR-0X: description` |
| Evidence | `docs/scm/evidence/` |

---

## Approval (non-requester only, before branching)

- [ ] Sections 1–7 match Part A (A2)
- [ ] Target method(s) exist in `97281_97337_97519_97650.py` at `v1.0-baseline`
- [ ] Labels added: `CR-0X`, category, `approved`
- [ ] Owner assigned; milestone `v1.1` set
- [ ] Project card moved from **Proposed** to **Approved**

Approved by: @<github-username>   Date: <DD/MM/YYYY>
