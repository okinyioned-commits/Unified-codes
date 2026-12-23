# UI/UX Pro Max Upstream Source, Licence and Supply-Chain Review

**Review date:** 2026-12-23  
**Reviewed source:** `nextlevelbuilder/ui-ux-pro-max-skill`  
**Recorded skill metadata version:** 2.15.0  
**Decision:** Conditional review only — do not install or redistribute the CLI/bundled skill as an approved production dependency yet.

## 1. Review scope and method

The review inspected the upstream repository's current default-branch files through the connected GitHub source:
- Root `LICENSE`
- `skill.json`
- `cli/README.md`
- `cli/package.json`
- `cli/package-lock.json`
- `cli/assets/skills/ui-styling/SKILL.md`
- `cli/assets/skills/ui-styling/LICENSE.txt`
- `SECURITY.md`
- Upstream issues #481 and #544 and the maintainer response on #544.

This is a source-document and manifest review. It is not a legal opinion, complete code audit, malware analysis, npm registry tarball verification, or executed dependency vulnerability scan.

## 2. Findings

### F-01 — Root project licence declares MIT

The inspected root `LICENSE` contains the MIT licence and Next Level Builder copyright notice. The inspected `skill.json` and `cli/package.json` also declare MIT. Any redistribution of MIT-covered files must retain the required copyright and permission notice.

**Status:** Observed in current source; file-specific scope still requires care.

### F-02 — CLI README inconsistency was corrected in repository source, but published v2.15.0 may retain old text

Upstream issue [#481](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/481) recorded a prior `CC-BY-NC-4.0` statement in `cli/README.md`. The issue is closed. The current default-branch `cli/README.md` inspected during this review now says MIT.

In the maintainer response on [issue #544](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/544), the maintainer states that CLI v2.15.0 was published before the README correction and may still contain the old CC-BY-NC-4.0 text in its npm tarball. The response identifies the root licence and package metadata as authoritative, but the published artifact itself has not been independently inspected here.

**Status:** Repository documentation corrected according to inspected source; exact published v2.15.0 artifact not verified. Do not rely on the npm tarball's embedded README without checking the actual artifact and its notices.

### F-03 — Bundled ui-styling licence mismatch remains unresolved

The inspected `cli/assets/skills/ui-styling/SKILL.md` frontmatter declares MIT, while the same directory contains `LICENSE.txt` with Apache License 2.0 text. Upstream issue [#544](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/544) is open. A maintainer response explicitly acknowledges that the mismatch remains unresolved and says an owner decision is needed.

**Status:** Open upstream licensing ambiguity. Do not redistribute or vendor the `ui-styling` subskill until the upstream owner resolves the conflicting notices or provides an authoritative scope statement.

### F-04 — Version alignment requires clarification before pinning the CLI

The inspected `skill.json` declares version `2.15.0`, while the inspected current-default-branch `cli/package.json` and `cli/package-lock.json` each declare `2.5.0`. This may reflect a repository state or release synchronization issue; this review does not infer which artifact is intended for adoption.

**Status:** Version discrepancy observed. Require a release/tag-specific source pin and a verified npm artifact before installation.

### F-05 — Dependency inventory is present, but vulnerability status is not established

The inspected lockfile records package versions, registry URLs, integrity hashes and licence metadata for dependencies. The package manifest declares direct dependencies using semver ranges. This review did not run `npm audit`, OSV, Dependabot, CodeQL, malware scanning or a full transitive dependency policy review.

The upstream `SECURITY.md` describes private vulnerability reporting and identifies installer path writes and npm supply-chain concerns as in-scope.

**Status:** Inventory observed; security scan and policy review outstanding. No clean security bill of health is claimed.

### F-06 — Upstream install command is not a pinned reproducible install

The upstream skill metadata documents `npx ui-ux-pro-max-cli init --ai {{platform}}`. This command does not itself pin an exact CLI version or package integrity in the recorded invocation.

**Status:** Do not execute as a production installation instruction. A future pilot must pin an approved release, verify its provenance and integrity, and use a controlled test environment.

## 3. Decision and controls

1. Retain the upstream metadata as a research reference only.
2. Do not install the CLI into production or automatically propagate it to participating repositories.
3. Do not vendor or redistribute the `ui-styling` subskill until its licence mismatch is resolved by the upstream owner.
4. Before any controlled pilot, select a specific release/tag and compare its source, package metadata, lockfile and published npm tarball.
5. Run dependency vulnerability and licence inventory scans against the exact pinned artifact in an isolated environment.
6. Review installer code for path traversal, overwrites, unexpected network access, credential handling and other file-system side effects.
7. Record an explicit local approval for the pilot repository. This shared review does not grant any other institution permission to adopt or install the dependency.

## 4. Gate outcome

<badge>CONDITIONAL / BLOCKED FOR INSTALLATION</badge>

The upstream project remains useful as a design-intelligence reference. The shared service may continue developing independently maintained neutral tokens, CSS primitives, documentation and tests. CLI installation, bundled-skill redistribution and production adoption remain blocked pending resolution and verification of the findings above.

## 5. Evidence references

- [Upstream root licence](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/LICENSE)
- [Upstream skill metadata](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/skill.json)
- [Upstream CLI package manifest](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/cli/package.json)
- [Upstream CLI package lock](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/cli/package-lock.json)
- [Upstream security policy](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/SECURITY.md)
- [Issue #481 — prior CLI licence metadata inconsistency](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/481)
- [Issue #544 — commercial-use and bundled subskill clarification](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/issues/544)
