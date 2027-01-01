# DESIGN.md — Project design contract

Status: [draft | owner-approved]
Approved reference: [version, commit or decision reference; none if not approved]
Scope: [screens/components, platforms, exclusions]

## Requirements and identity

- User goals, critical flows and functional constraints: [fill].
- Product identity, tone and visual direction: [fill with approved traits].
- Existing approved design: [reference to screenshots, source tokens/components and decisions].
- Preserve existing behavior, architecture, persistence and visual identity. A reference is inspiration, not permission to redesign. Mark unapproved design proposals as draft and obtain owner approval before changing the approved contract or implementing visual changes beyond scope.

## Palette and semantic tokens

Record approved values and actual contrast combinations, not guessed brand colors. Include units and references to existing implementation tokens.

| Semantic role | Light | Dark | Other supported themes | Source |
|---|---|---|---|---|
| Background and surfaces | [value] | [value] | [value] | [reference] |
| Primary and on-primary | [value] | [value] | [value] | [reference] |
| Text and secondary text | [value] | [value] | [value] | [reference] |
| Borders and focus | [value] | [value] | [value] | [reference] |
| Success, warning, error, disabled | [value] | [value] | [value] | [reference] |

## Typography and spacing

- Font stack and licensing/source, fallback, hierarchy, size, weight, line height: [fill].
- Spacing scale and density, corner radius, borders, shadows and icon treatment: [fill].
- No remote font, asset, external dependency or license change without authorization.

## Responsive layout

- Supported platforms, breakpoints, container widths, alignment, navigation and reading order: [fill].
- Small viewport behavior, wrapping, overflow, landscape and enlarged text: [fill].
- For mobile/native or hybrid apps: specify status/navigation bars, insets, safe areas, orientation, keyboard/IME and the single layer responsible for each inset.
- Preserve approved layout at relevant sizes; avoid horizontal overflow, clipped controls and double padding.

## Components and states

Record reusable components, anatomy, size, content, variants and existing implementation references.

| Component | Approved pattern | States to verify | Source |
|---|---|---|---|
| Navigation | [fill] | active, focus, disabled | [reference] |
| Action buttons | [fill] | default, pressed, loading, disabled, focus | [reference] |
| Inputs and selectors | [fill] | empty, dirty, valid, invalid, keyboard, disabled | [reference] |
| Lists, cards and dialogs | [fill] | empty, loading, error, open, close, focus | [reference] |
| Feedback | [fill] | success, warning, error, offline when applicable | [reference] |

## Interaction, accessibility and themes

- Keyboard navigation, focus visibility/order/return, accessible names, error messages and assistive-technology behavior: [fill].
- Touch target, contrast and text-resize criteria for supported platforms; document measurable values and applicable standards: [fill].
- Theme mapping, system preference, explicit selection and persistence: [fill if applicable].
- Motion, reduced-motion alternative and input behavior: [fill].
- Do not infer functional rules, data limits or validation behavior from a mockup.

## Visual QA and approval

- Baseline evidence and source commit: [fill].
- Viewport/device/theme matrix and visual acceptance criteria: [fill]; verify actual UI state and meaningful interaction, not just screenshots.
- Test keyboard/IME, focus, contrast, enlarged text, responsive overflow and affected flows. For native/hybrid targets, distinguish browser, emulator and physical-device evidence. Record what was not tested.
- Compare before/after with fictitious data. Record exact SHA, screenshots/observations, tests, findings and limits in the established handoff; avoid a duplicate project state record.
- Request owner approval for any new visual direction. Do not copy third-party brands, logos, fonts, assets or design documents without checking their specific rights and authorization. Prefer original, existing and free resources. Do not incur spending, install tools, trigger CI, merge or publish without explicit owner approval.
