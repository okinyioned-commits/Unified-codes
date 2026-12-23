# Interface Assurance Plan

**Plan ID:** [IAP-YYYY-NNN]  
**Product/repository:** [name and URL]  
**Release or commit under test:** [immutable identifier]  
**Test owner:** [role]  
**Independent reviewer:** [role]  
**Institutional approver:** [role/name]  
**Status:** Draft / Approved / Executing / Passed / Failed / Accepted with risk

## 1. Scope

- User journeys and components covered:
- Supported browsers and versions:
- Supported viewport sizes:
- Supported input modes:
- Supported assistive technologies:
- Supported languages and locales:
- Exclusions and rationale:

## 2. Acceptance criteria

| Area | Required outcome | Method | Evidence |
|---|---|---|---|
| Semantic structure | Landmarks, headings, labels and relationships are meaningful | Manual + automated inspection | [link] |
| Keyboard | All interactive functions usable without pointer | Keyboard test | [link] |
| Focus | Focus is visible, ordered and not obscured | Manual test | [link] |
| Contrast | Text and non-text contrast meet scoped requirements | Contrast analysis | [link] |
| Zoom/reflow | Content remains usable at supported zoom and narrow widths | Browser test | [link] |
| Motion | Reduced-motion preference is respected | Preference emulation | [link] |
| Forms/errors | Labels, instructions and errors are programmatically associated | Manual + automated | [link] |
| Interaction states | Loading, empty, success, error and disabled states are understandable | Scenario test | [link] |
| Performance | Product-specific budgets are met | Measurement | [link] |
| Security/privacy | Data handling and permissions match approved scope | Security review | [link] |

## 3. Test environment

- Build and commit:
- Browser/device matrix:
- Operating systems:
- Network conditions:
- Test data and privacy safeguards:
- Test tools and versions:

## 4. Defect register

| Defect ID | Criterion | Reproduction steps | Impact/severity | Owner | Fix commit | Retest result |
|---|---|---|---|---|---|---|
| [D-01] | [criterion] | [steps] | [severity] | [role] | [sha] | [status] |

## 5. Results

- Automated checks:
- Manual checks:
- Assistive-technology checks:
- Responsive and browser checks:
- Visual regression checks:
- Open defects:
- Known limitations:
- Residual risks:

## 6. Acceptance decision

- Independent assurance conclusion:
- Institutional approver decision:
- Accepted scope:
- Conditions or exceptions:
- Evidence links:
- Decision date:

A green automated test is not, by itself, proof of full WCAG conformance, security, usability or production readiness. Any conformance claim must identify its standard, version, scope, method and evidence. Only the named institution's authorised approver may accept its product.
