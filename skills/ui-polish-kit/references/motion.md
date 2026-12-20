# Touch and motion

Describe the state change before choosing an effect. Use native transitions where available. Avoid unsolicited motion on a reading surface. Keep the same result, focus and completion callbacks in the reduced-motion path.

| Interaction | Testable behavior |
|---|---|
| Press | Show feedback on contact. Activate on a valid release, discard when dragged away. Keep the tap surface fixed. Avoid applying a second press effect to a native button. |
| Tab or filter | Set selection and semantics immediately. Move one marker from its current position. A new tap redirects it without waiting for completion. Resize the marker after layout or font changes. |
| Drill-in / Back | Preserve visual direction, return anchor, scroll and focus. Reversing a swipe restores the original screen without firing its action twice. |
| Reorder / undo | Keep keys stable so items move from their prior position. Give keyboard users an alternative. On undo restore the original position and focus. |
| Counts and progress | Announce the meaningful final value once. If interpolating, never invent progress or obscure an error. |
| Expand / collapse | Start near the trigger and keep the open panel connected to it. Preserve a reachable close action during the transition. |

## Starting points for a missing motion system

Consider a subtle 0.97 press scale on the **inner** shape, 90 ms in and 180 ms out. Try 150 ms for selection and 220 ms for a short slide. Prefer immediate state for frequently repeated actions. These timings are examples. Respect the host's motion tokens and observed latency. Prefer transforms and opacity for a moving decoration. Avoid large animated blurs, forced layout on every pointer event and long blocking JavaScript callbacks.

## A draggable sheet

- Use the framework's sheet and scroll coordination whenever possible. For a custom sheet, start at the **displayed** position on pointer-down, including during an ongoing settle. Cancel the prior animation and its pending completion without jumping to its end.
- Let the inner list consume scroll until the boundary. After intent is clear, track vertical displacement with the finger. Apply resistance only beyond bounds. Avoid stealing a horizontal back gesture or swallowing a small tap.
- At release consider position **and** recent velocity. Project a short distance along the finger direction to pick an allowed resting point. Clamp to valid stops and use the release velocity for a native settle if supported. A quick flick and slow drag ending at the same coordinate may have different destinations. Avoid inventing one threshold for every sheet height.
- On cancellation, restore the prior valid state. Re-grab halfway, reverse and release. Verify focus, scroll lock, background inertness and cleanup after dismissal, including rotation and resizing while the keyboard is open.

## User preferences

On web check `prefers-reduced-motion: reduce` in CSS and in imperative animation code, including live changes. In Flutter use `MediaQuery.disableAnimationsOf(context)` and stop active controllers as needed. In SwiftUI use `accessibilityReduceMotion`. Replace movement with instant selection, a border or a color plus a label. Keep real loading and error feedback. Transparency, contrast, sound and haptics have separate controls.

Inspect a rapid action sequence on lower-powered hardware where available. Record observable long frames, duplicated actions or lost focus. Browser emulation cannot establish haptic quality or on-device frame rates.
