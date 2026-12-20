# One Apple-style pass, three distinct responsibilities

Use this workflow for an iPhone-style request, an iOS counterpart of another client or an explicit request to combine the Apple design skills. Keep one feature, one state model and one verification path. All three passes work offline from this file and [motion](motion.md). Avoid automatically downloading tools or styling an entire product.

## Identify companions by source, not just name

The first two upstream manifests **both declare `name: apple-design`**. Never assume a bare invocation selects the right one. If companion skills are already available, inspect their descriptions and origin. Consult the matching source by its installed path or unique provider namespace. Use the matching role below for any missing or ambiguous companion. Keep existing installations intact. Do not let a second pass reset the accepted hierarchy, motion preferences or user choices.

| Role in this kit | Optional reference and exact revision reviewed | Output handed to next pass |
|---|---|---|
| **Structure** | [Peilin Wu, apple-design-skill](https://github.com/dickwu/apple-design-skill/blob/eb3fb3a0dccdd957c53a48a28c258cd9163d942b/SKILL.md) | Native component choice, hierarchy, text sizes, contrast and hit boundaries |
| **Interaction** | [Emil Kowalski, apple-design](https://github.com/emilkowalski/skills/blob/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/apple-design/SKILL.md) | State transitions, gesture cancellation, feedback and reduced-motion behavior |
| **Material** | [Armagan Amcalar, liquid-glass-js](https://github.com/dashersw/liquid-glass-js/tree/78cb6ccb0b9987bb60a88b14ccbd13a9e6e8ab2a) | A decision on legibility, implementation cost and fallback for floating chrome |

The third item is a web library. This kit uses dashersw's repository as one concrete example. Confirm the owner if the user means a specific implementation. Packages with similar names can have different owners and APIs. The kit ships no third-party implementation, Apple assets or copies of Apple's guidelines.

## 1. Structure before effects

- Start by tracing the task with effects off. For iOS prefer standard navigation, search, menus, sheets and tab bars where they fit. Preserve back gestures and restoration. Keep destinations stable when a filter changes. In a native app prefer system text styles, semantic colors and appropriately weighted symbols with accessible labels.
- Use [foundations](foundations.md) for geometry, type, optical margins, image bounds, adjacent hit targets and dark appearance. Test a small phone, landscape safe areas, the largest supported Dynamic Type sizes, VoiceOver order, Voice Control names, bold text, increased contrast and an external keyboard. Avoid absolute heights that clip localized labels. Reflow tight controls instead.
- For a sheet, separate the visible grabber from its hit region. Give a long list a scrollable body. Keep Close or Cancel reachable with a keyboard or screen reader. A short selection can commit immediately and mark the current choice. A destructive decision needs a specific action label.
- Preserve native Android or web behavior on other platforms. Use the [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) for current platform requirements. Do not present sample values as universal Apple requirements.

## 2. Interaction on the same geometry

Use the [motion checks](motion.md). Follow direct manipulation during drag, interrupt motion on re-grab and return focus after dismissal. A floating selection indicator must track the selected item after rotation, font scaling or a fast second tap. Give the item a persistent selected state even while the visual indicator is moving. No essential action may require a swipe alone.

## 3. Put material where it explains depth

1. Identify floating controls and the content scrolling behind them. Keep dense rows, inputs, body text and neighboring panels legible on stable surfaces. Do not stack glass on glass. If nothing needs visual separation, finish with the opaque design.
2. On native Apple platforms prefer the system's own presentation on supported OS versions. Check availability before using newer APIs. Respect Reduce Transparency and Increase Contrast, and check Reduce Motion independently. In Flutter or React Native, limit blur to the clipped surface, profile on device and provide an opaque theme color. Avoid double blur where a native bar already has material.
3. For web, start with an opaque fallback. Enable a bounded translucent layer only when supported, after testing over black, white, textured and moving backgrounds. Respect `prefers-reduced-transparency`, `prefers-contrast` and forced colors where available. Offer an explicit solid appearance when platform detection is incomplete. Keep accessible HTML controls above any decorative layer. See the [standalone example](../assets/navigation.html).
4. If the user specifically asks for dashersw's WebGL library, first inspect the pinned source and the project's dependency policy. The examined [Container](https://github.com/dashersw/liquid-glass-js/blob/78cb6ccb0b9987bb60a88b14ccbd13a9e6e8ab2a/container.js) requests WebGL and samples `document.body` using `html2canvas`. Do not attach that capture path to private screens. For a suitable non-sensitive demo, isolate it on a page with synthetic content, load reviewed local dependencies in the documented order and test missing WebGL, failed sampling, context loss, resizing, stale snapshots, unmount and resource cleanup. Preserve the solid controls if any condition fails. Do not install an unrelated npm namesake.
5. Repeat the original task. If motion obscures state, material reduces contrast or frame time spikes, simplify that layer first. Report the chosen fallback and what you actually ran.

## Worked handoff

For “polish my two-view filter on iPhone”, use a short native segmented control or a labeled group of exclusive web buttons. Allocate equal touch surfaces, reflow long labels and expose the active value. On change, update content and selection in one event. Move a decorative indicator inside the control only when motion is allowed. If the filter floats above a scrolling list, try one bounded material with a solid switch. Exercise two quick taps, rotation, keyboard focus, reduced motion and solid mode. Record the remaining platform differences.
