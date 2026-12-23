# Base Design-System Starter

This directory provides a small, brand-neutral token foundation for participating projects.

## Files

- `tokens/tokens.json`: machine-readable token source and accessibility thresholds.
- `tokens/tokens.css`: CSS custom properties corresponding to the token source.

## Usage

Import `tokens/tokens.css` into a project, then build semantic components in that project's own framework. Example:

```css
.button-primary {
  color: var(--color-on-primary);
  background: var(--color-primary);
  border-radius: var(--radius-md);
  padding: var(--space-2) var(--space-4);
  font: inherit;
}
.button-primary:focus-visible {
  outline: 3px solid var(--color-focus);
  outline-offset: 2px;
}
```

## Adoption rules

1. Treat these as neutral defaults, not a mandated institutional brand.
2. Each adopter creates and approves its own theme layer, component APIs and content patterns.
3. Do not assume that token adoption establishes accessibility conformance; test rendered interfaces in context.
4. Respect reduced-motion preferences and provide visible keyboard focus in implemented components.
5. Record local deviations and the approving authority in that repository's adoption profile.

This is a token starter, not a finished component framework. It does not grant cross-repository access or authority.
