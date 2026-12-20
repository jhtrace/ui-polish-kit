# Space, type and controls

## Establish the local scale

Read the theme and measure a working adjacent screen. Choose the logical leading edge of the **content** column. Compare visible glyphs or image bounds at the intended scale. Transparent padding inside an image can make a correct box gap look twice as large. Handle right-to-left layout with leading/trailing positioning. Keep the back arrow's target independent from the title position.

Use these starting values only when the product has no convention, or the user asks for the 4/8 system. They describe logical sizes at default text scale.

| Relationship | Starting value | Verify |
|---|---:|---|
| Icon to short label or optical adjustment | 4 | Glyph looks centered without reducing its hit area |
| Label to field, items within a group | 8 | The label clearly belongs to this field |
| Card inset / phone edge | 16 | Symmetric vertical padding, aligned with other content |
| New section | 24 | More room before the heading than below it |
| Adjacent independent touch controls | 8 gap | Both edges are tappable without hitting the neighbor |
| Comfortable touch target | 48 × 48 | Measure the outer interactive element in logical units |

Use multiples of four for small corrections. Preserve platform insets, baselines, hairlines and intrinsic asset sizes. A 4-unit correction is not a reason to snap every dimension. Separate the paint from the hit area. A 20 icon or 32-high capsule may sit inside a 48-high button. Avoid overlapping invisible hit areas. Integrated segments can meet at a clearly owned boundary. Use 44 × 44 pt as an iOS platform reference and 48 × 48 dp for Material. A 48 CSS px touch target is a product preference. Desktop density, inline links and platform accessibility requirements need separate judgment.

## Typography

Use semantic text styles. Sample size/line pairs for a compact app at a base scale of 1× are 12/16 captions, 14/20 metadata, 16/24 body or input, 18/24 section, 20/28 title, 24/32, 28/36 and 32/40 display. Select a few styles. Reserve 12 for secondary content. Never hide essential instructions in 8-unit text. On iOS keep Dynamic Type and the user's larger sizes. CSS px, pt, dp, sp and Flutter logical pixels have different meanings. A screenshot pixel count alone cannot establish the rendered font size.

- Use the project's font family and real weights. Check that the font finishes loading, fallback glyphs (especially Hangul, emoji and digits) align, and the default browser zoom has not been countered with a transform. Avoid negative tracking on unfamiliar scripts.
- Try a long Korean label, a word without spaces, a large localized value and 200% text. Allow rows to grow, move a trailing action below or collapse secondary chrome before truncating an action or error. Keep primary actions reachable with the keyboard up.
- For sharp assets use vectors or a properly sized raster for the device pixel ratio. Check aspect, intrinsic padding, crop, loading and failure. Test a missing image on a slow connection.

## Color and hierarchy

Name colors by purpose (surface, label, muted, action fill, on-action, outline, focus, danger). Resolve each pair in both themes including selected, pressed, disabled and error states. Preserve one dominant action where appropriate. Use shorter copy and alignment before adding badges, shadows or card containers. Choose repeated rows for comparable items, cards for groups with their own actions.

For WCAG AA text aim for at least 4.5:1, or 3:1 for large text (18 pt regular or 14 pt bold in WCAG terms). Aim for 3:1 where non-text contrast applies to essential boundaries and indicators. Verify the actual composite over photos, gradients and transparent materials. Sample the worst background and scroll position. Do not communicate state by hue alone. Pair selection with a mark, shape or label and expose it to assistive technology.

Keep icon weights, baseline and perceived size consistent. Reserve filled icons for a systematic state change. Give icon-only controls localized accessible names. Hide decorative duplicates from the accessibility tree. Validate focus order, hover, visible focus and keyboard activation separately.
