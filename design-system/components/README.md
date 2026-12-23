# Framework-neutral component primitives

The accompanying `components.css` provides starter styling for common semantic HTML patterns. It is deliberately framework-agnostic; it does not replace accessible markup, application logic or product-specific testing.

## Available classes

| Class | Intended semantic element |
|---|---|
| `ui-skip-link` | An anchor linking to the page's main content |
| `ui-button ui-button--primary` | A native `button` for the primary action |
| `ui-button ui-button--secondary` | A native `button` for a secondary action |
| `ui-card` | A section or article grouping related content |
| `ui-field` | A wrapper grouping a label, control and help/error text |
| `ui-label` | A native label associated with a form control |
| `ui-input` | A native input, select or textarea where appropriate |
| `ui-help` | Supporting text referenced by the control |
| `ui-error` | Error text referenced by the control |
| `ui-alert` | A status region; use a suitable live-region role when dynamic |
| `ui-visually-hidden` | Text visually hidden but available to assistive technology |

## Example

```html
<a class="ui-skip-link" href="#main">Skip to main content</a>
<main id="main">
  <section class="ui-card" aria-labelledby="profile-heading">
    <h2 id="profile-heading">Profile</h2>
    <div class="ui-field">
      <label class="ui-label" for="display-name">Display name</label>
      <input class="ui-input" id="display-name" name="displayName"
             aria-describedby="display-name-help">
      <p class="ui-help" id="display-name-help">Shown on your profile.</p>
    </div>
    <button class="ui-button ui-button--primary" type="submit">Save</button>
  </section>
</main>
```

## Required adopter checks

- Use native semantic elements and correctly associated labels.
- Give every icon-only control an accessible name.
- Connect help and error messages with `aria-describedby`; set `aria-invalid="true"` when appropriate.
- Use `role="status"` or `role="alert"` only when the message behaviour warrants it.
- Confirm focus visibility, keyboard order, contrast, zoom/reflow and touch target sizing in the rendered product.
- Test disabled, loading, validation, empty and error states.

These primitives are a starting point, not a claim of WCAG conformance. Each adopting repository must test its own implementation and record its own acceptance.
