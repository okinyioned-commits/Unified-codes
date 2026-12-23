# Component and Validation Roadmap

## Delivered in this phase

- Brand-neutral starter design tokens in JSON and CSS.
- A minimal token validator for required groups, six-digit colours and selected WCAG AA text-contrast pairs.
- A GitHub Actions workflow that runs the validator for relevant pull-request changes and pushes to `main`.

## Not yet delivered or claimed

- No React, Vue, Svelte or other framework component package.
- No visual-regression, browser, keyboard-interaction or assistive-technology test suite.
- No full WCAG conformance claim.
- No upstream UI/UX Pro Max CLI installation or runtime security approval.
- No institution has been automatically enrolled or declared compliant.

## Next implementation gates

1. Confirm the target framework and supported versions for a reusable component package.
2. Add a small accessible component set with documented APIs and examples.
3. Add browser-based keyboard, responsive and interaction tests.
4. Add visual regression only after selecting a stable browser and screenshot baseline.
5. Require each institution to approve its own theme and adoption profile.
6. Review workflow permissions, action pinning and dependency policy before production use.

## Governance

The shared token foundation is optional and brand-neutral. Each adopter owns its own interface decisions, approval evidence and operational acceptance. Changes here do not authorise cross-repository access or transfer institutional governance.
