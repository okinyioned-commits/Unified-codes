# Component and Validation Roadmap

## Approved architecture

On 2026-12-23, the six-capability architecture was approved for the shared UI/UX design-engineering service. The complete mandates, outputs, boundaries, operating lifecycle and evidence gates are defined in [CAPABILITY-CHARTER.md](./CAPABILITY-CHARTER.md).

The six capabilities are:
1. Design Intelligence
2. Design Systems
3. Component Engineering
4. UX Research
5. Accessibility and Quality Assurance
6. Design Governance

This is a shared capability structure, not a new institution. Each adopter retains its identity, governance, data ownership, security boundary and acceptance authority.

## Delivered in this proposal

- Brand-neutral starter design tokens in JSON and CSS.
- Framework-neutral CSS primitives for common interface patterns and focus/reduced-motion support.
- A minimal token validator for required groups, six-digit colours and selected WCAG AA text-contrast pairs.
- A GitHub Actions workflow that runs the validator for relevant pull-request changes and pushes to `main`.
- A capability charter and institution-specific autonomy / adoption boundaries.
- An upstream source/licence/supply-chain review with explicit installation blockers.
- UX research plan, design decision record and interface assurance plan templates.

## Upstream review outcome

The root upstream source declares MIT, but the review found an unresolved MIT-versus-Apache-2.0 notice conflict in the bundled `ui-styling` subskill, a published-artifact README caveat for CLI v2.15.0, and a version alignment discrepancy between inspected `skill.json` and CLI package files. A complete dependency vulnerability scan and installer code review have not been run.

See [UPSTREAM-SOURCE-AND-SUPPLY-CHAIN-REVIEW.md](./UPSTREAM-SOURCE-AND-SUPPLY-CHAIN-REVIEW.md) and the updated [source manifest](./source-manifest.json).

**Decision:** the upstream project may be used as a research reference. CLI installation, production adoption and redistribution of the conflicted `ui-styling` subskill remain blocked pending exact-artifact verification, upstream licence resolution and security review. The shared service continues with independently maintained neutral assets.

## Not yet delivered or claimed

- No React, Vue, Svelte or other framework component package.
- No visual-regression, browser, keyboard-interaction or assistive-technology test suite.
- No full WCAG conformance claim.
- No upstream CLI installation or runtime security approval.
- No complete source-code audit, npm tarball verification or dependency vulnerability scan.
- No institution has been automatically enrolled or declared compliant.
- No application has been institutionally accepted through this service.

## Implementation gates

1. **Foundation and source assurance:** source review is documented; upstream installation remains blocked on unresolved licence/version and supply-chain findings.
2. **Research and design systems:** use the new UX research, design decision and assurance templates; develop theme profiles and local adoption profiles.
3. **Component engineering:** select a pilot framework only after an authorised adopter confirms its stack and supported versions; then publish a small semantic component set with documented APIs and examples.
4. **Accessibility and quality assurance:** add browser-based keyboard, responsive, reduced-motion and suitable assistive-technology tests; add visual regression only after defining a stable baseline.
5. **Institutional pilot:** obtain explicit scope approval from one participating institution, complete its local profile, gather evidence and obtain its own authorised acceptance.
6. **Controlled scaling:** repeat a separate adoption and acceptance process for each additional institution.

## Acceptance rule

A gate passes only when its required evidence is recorded and reviewed. Passing the token validator does not prove full accessibility, usability, security or production readiness. The shared service cannot accept an institution's application on that institution's behalf.

## Governance

The shared token foundation is optional and brand-neutral. Each adopter owns its own interface decisions, data, approval evidence and operational acceptance. Changes here do not authorise cross-repository access or transfer institutional governance.
