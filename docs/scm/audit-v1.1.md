# Configuration Audit – v1.1

- Auditor: Mohamad Shafiq
- Date: 26 December 2026
- Version audited: main at `ae13f6a` (program code unchanged since `6662eea`)
- Criteria: A4.3 and Fig. A4.4

## Checks

1. Issue has the `approved` label, added by a non-requester
2. Only the A2 method(s) changed
3. Branch, commit and PR names follow A4.2
4. `# SIMULATED CR-0X:` comment is in the code
5. PR approved by a non-author before merge
6. Issue, branch, commits, PR and evidence link up

| CR (Issue / PR) | 1 | 2 | 3 | 4 | 5 | 6 | Notes |
|---|---|---|---|---|---|---|---|
| CR-01 (#3 / #4) | Pass | Pass | Pass | Pass | Pass | Pass | |
| CR-02 (#1 / #6) | Pass | Pass | Pass | Pass | Pass | Pass | Adds `read_password()`, as described in A2. PR title has an extra space before the colon. |
| CR-03 (#5 / #7) | Pass | **Fail** | **Fail** | Pass | Pass | Pass | N1, N2, N3 |
| CR-04 (#2 / #8) | Pass | Pass | Pass | Pass | Pass | Pass | Adds a unit test file. |

## Release checks

| Check | Result |
|---|---|
| `v1.0-baseline` tag still exists | Pass |
| `CHANGELOG.md` lists CR-01 to CR-04 | Pass |

## Notes

- **N1 (check 2):** CR-03 also changed `display_login()`, `display_main_system_menu()` and `display_claim_management()` to pass the username. A2 does not list them. Recorded in Part B, Section B4.
- **N2 (check 3):** Commit `a922436` has `#5` without brackets. Not fixed, to avoid rewriting history.
- **N3 (check 6):** PR #7 reports 2 passing unit tests, but the test file was removed before merge (`3235521`), so that result cannot be re-run from main.

## Overall result

**Passed with recorded deviations (N1, N2) and one verification limitation (N3). Cleared for v1.1 (demonstration only).**
