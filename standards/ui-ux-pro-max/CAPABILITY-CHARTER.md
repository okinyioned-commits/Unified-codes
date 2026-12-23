# Shared UI/UX Design-Engineering Service — Capability Charter

**Architecture decision:** Approved by the user on 2026-12-23  
**Status:** Capability structure approved; implementation and operational acceptance remain staged  
**Technical home:** `okinyioned-commits/Unified-codes`  
**Upstream reference:** [UI/UX Pro Max Skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

## 1. Purpose

Establish a reusable design-engineering service that helps participating institutions create understandable, accessible, consistent, responsive and maintainable digital products. The service turns design knowledge into usable interfaces, tested components and documented standards.

It is a **shared capability**, not a new constituent institution and not a governing authority over participating institutions. It may provide expertise, reusable technical assets and assurance evidence. Each adopting institution retains its identity, mission, mandate, constitution, data ownership, security boundary, approval authority and operational acceptance decision.

## 2. Approved capability structure

The service is organised into six capabilities. The six capabilities are work domains, not six autonomous institutions. Their delivery may be combined on a project, but the outputs and accountability of each capability must remain identifiable.

### Capability 1 — Design Intelligence

**Mandate:** Research and translate relevant design knowledge into evidence-informed recommendations.

**Core work**
- Maintain a curated, version-recorded reference of UI styles, layout patterns, colour systems, typography, interaction patterns and data-visualisation approaches.
- Compare patterns against the users, tasks, device context, technology stack and risk profile of the requesting project.
- Track upstream changes and distinguish verified facts from vendor or upstream catalogue claims.
- Produce design options with rationale, trade-offs, source provenance and known limitations.

**Required outputs:** design-research brief; pattern comparison; source and version record; recommendation with rationale; unresolved questions and risks.

**Boundary:** recommendations are advisory until the requesting institution's authorised reviewer accepts them.

### Capability 2 — Design Systems

**Mandate:** Create and maintain reusable, adaptable foundations for visual and interaction consistency.

**Core work**
- Maintain design tokens for colour, typography, spacing, sizing, borders, elevation, motion and responsive breakpoints.
- Define semantic themes, layout rules, content patterns and component specifications.
- Provide neutral defaults and institution-specific theme profiles without imposing a universal brand.
- Version the design-system assets and document compatibility, migration and deprecation.

**Required outputs:** token source; theme profile; component specifications; usage guidance; version and change log.

**Boundary:** shared defaults do not override local brand, cultural, language, legal or institutional requirements.

### Capability 3 — Component Engineering

**Mandate:** Turn approved interface specifications into reliable, reusable and documented software components.

**Core work**
- Build semantic, responsive components for an explicitly selected framework and supported versions.
- Define component APIs, states, keyboard behaviour, error handling and responsive behaviour.
- Provide examples, integration guidance, tests and release notes.
- Keep framework-specific packages modular so an institution can adopt only what fits its own stack.

**Required outputs:** source package; API documentation; examples; component tests; release and compatibility notes.

**Boundary:** no framework is assumed for all institutions. A framework package must not be started until its target users and supported versions are explicitly selected.

### Capability 4 — UX Research

**Mandate:** Ensure that interfaces reflect real user goals, constraints and tasks.

**Core work**
- Identify user groups, tasks, contexts of use and accessibility needs.
- Map journeys, workflows, information architecture and content needs.
- Use interviews, observation, surveys, prototype tests or product analytics when appropriate and authorised.
- Record usability findings, severity, evidence, design changes and unresolved friction.

**Required outputs:** user/task profile; journey or workflow map; research protocol; findings report; prioritised usability backlog.

**Boundary:** collect only the information needed for the approved research purpose. Respect privacy, consent, retention rules and the institution's data controls.

### Capability 5 — Accessibility and Quality Assurance

**Mandate:** Verify that implemented interfaces work reliably across supported users, devices and interaction modes.

**Core work**
- Assess semantic structure, accessible names, contrast, keyboard operation, focus visibility, zoom/reflow, reduced motion and error communication.
- Test responsive layouts, interaction states, supported browsers and assistive-technology combinations proportionate to risk.
- Add automated checks, browser-based tests and visual regression where the environment supports reliable baselines.
- Review performance, security and data-visualisation clarity as part of product quality.
- Record defects, severity, retest evidence and residual risk.

**Required outputs:** test plan; automated and manual results; defect register; retest evidence; accessibility and quality assessment.

**Boundary:** a passing automated check is not proof of full accessibility or security conformance. Conformance statements require a defined scope, suitable methods, evidence and authorised review.

### Capability 6 — Design Governance

**Mandate:** Make design decisions traceable, reviewable and locally accountable.

**Core work**
- Maintain design decision records, standards versions, ownership and change history.
- Define review gates, exception handling, risk escalation and evidence requirements.
- Maintain each adopter's local adoption profile, approved scope, deviations and named approving authority.
- Assess the impact of shared-standard changes on adopters before release.
- Ensure that AI-generated or upstream-derived material is reviewed, tested and properly attributed before operational use.

**Required outputs:** design decision record; adoption profile; review checklist; exception record; release/change assessment; acceptance evidence.

**Boundary:** this capability governs the shared design standard and its evidence trail only. It does not acquire constitutional authority over any adopter, approve another institution's product on its behalf, or grant repository/data permissions.

## 3. How the service supports participating institutions

| Institution or work domain | Potential supported products | Example value |
|---|---|---|
| Research and scientific work | Research portals, digital archives, analysis dashboards, publication tools | Makes evidence easier to find, inspect, analyse and communicate. |
| Education and curriculum | Learning platforms, curriculum portals, digital libraries, assessments | Makes learning resources, course structures and assessments easier to navigate and use. |
| Intelligence and information work | Analytical workspaces, registries, reporting dashboards, controlled exchange interfaces | Clarifies complex information while respecting access controls and provenance. |
| Human development | Training portals, capability registries, development plans and assessment dashboards | Makes goals, progress and feedback easier to understand and act on. |
| Shared technology services | Admin consoles, workflows, APIs with human-facing interfaces and service portals | Improves consistency, operability and supportability without forcing one technology stack. |

These are support examples, not evidence that any such application already exists or has been adopted.

## 4. Standard delivery lifecycle

1. **Request and authorise:** record the requesting institution, product owner, intended users, purpose, scope, permitted data and approving authority.
2. **Discover:** research users, tasks, technology, constraints, risks and existing interfaces.
3. **Profile:** agree the local theme, language, accessibility needs, component scope and exceptions.
4. **Specify:** document journeys, information architecture, interface states and acceptance criteria.
5. **Prototype and validate:** test concepts with appropriate users or representatives before committing to implementation.
6. **Engineer:** implement approved components and product-specific functionality in the adopter's chosen stack.
7. **Assure:** run the agreed accessibility, responsive, interaction, browser, performance and security checks.
8. **Review and accept:** provide evidence to the adopting institution; its authorised authority alone makes the local acceptance decision.
9. **Maintain:** monitor defects, user feedback, dependencies, upstream changes and design-system versions.

A stage may be repeated or rejected where evidence is insufficient. Completing the lifecycle in one repository does not approve another repository.

## 5. Operating and authority model

- **Shared service:** maintains reusable methods, reference assets, technical foundations and quality guidance.
- **Requesting institution:** defines its needs, appoints its product owner, supplies authorised context and chooses whether to adopt the output.
- **Institutional approver:** reviews evidence and makes the final acceptance decision for that institution.
- **Independent reviewer:** may assess quality or assurance evidence but does not replace the institutional approver.
- **Repository owner:** controls repository permissions, branch protections, secrets, deployments and data access in that repository.

No automatic cross-repository access, data exchange, shared credentials, authority transfer or enrolment is created by this charter. Any integration requires explicit authorisation, a defined purpose, least-privilege access, provenance and a local approval record.

## 6. Current implementation boundary

The repository currently contains a brand-neutral token foundation, CSS primitives, a token validator and a GitHub Actions workflow in the proposal branch. These are starter assets only.

This approval records the six-capability architecture. It does **not** mean that:
- all six capabilities are fully staffed or implemented;
- UI/UX Pro Max has been installed or its entire upstream source, licence and dependencies have been audited;
- a production-ready framework component package exists;
- browser, assistive-technology, visual-regression or full WCAG conformance testing has passed;
- any institution has adopted the service or accepted an application;
- either existing pull request has been merged.

## 7. Implementation gates

| Gate | Work | Evidence required to pass |
|---|---|---|
| A — Foundation | Reconcile the capability charter with the shared standard; verify source, licence, dependencies and workflow permissions | Approved source review, pinned versions, dependency/security findings and updated source manifest |
| B — Research and system design | Add repeatable UX research templates, design decisions, theme and adoption profiles | Reviewed templates, examples and traceable design decisions |
| C — Engineering | Select a pilot framework based on an authorised adopter; implement a small semantic component set | Supported-version declaration, API docs, examples and component tests |
| D — Assurance | Add browser, keyboard, responsive, reduced-motion and appropriate assistive-technology testing | Reproducible test results, defects, retests and scoped assessment |
| E — Institutional pilot | Pilot with one institution only after its explicit participation and scope approval | Local adoption profile, product-owner sign-off, independent review and that institution's acceptance decision |
| F — Controlled scaling | Offer the reusable service to additional institutions individually | Separate adoption and acceptance records for each institution |

Gates are evidence-based. Progress to a later gate does not waive outstanding findings from an earlier gate.

## 8. Decision record

**Decision:** Approve the six-capability structure as the architecture of the shared UI/UX design-engineering service.

**Decision date:** 2026-12-23

**Approved scope:** capability structure, intended service purpose and the autonomy-preserving operating model described in this charter.

**Not approved by this decision:** production deployment, an upstream CLI installation, a particular frontend framework, cross-repository access, institutional enrolment, operational acceptance or merging of pull requests.

**Review trigger:** revisit this charter when the service scope, participating institutions, upstream dependency, security posture or acceptance model materially changes.
