---
name: ui-polish-kit
description: "Review or improve an existing mobile or web UI, refine layout, typography, touch, forms, navigation and accessibility, and verify changes across screen sizes. Includes coordinated Apple HIG, gesture and Liquid Glass guidance for iOS, Flutter and web. Use for UI·UX 개선, 화면 점검, 4·8 간격, 아이폰 느낌, 앱·웹 비교. Keep review-only requests read-only."
---

# UI Polish Kit

Respond in the user's language. Keep the product recognizable. Start with the task a person is trying to finish and the precise place they struggle. A design observation is a hypothesis until measured or reproduced.

## Pick the work

- **Review or screenshot feedback** — give ranked findings and a concrete fix for each. No edits. Distinguish what the picture shows from interaction, size, semantics or contrast you could only verify on a running build.
- **Implement** — follow the requested scope and platform. Start with one reproducible path, change its smallest responsible component, then repeat the path. If asked for a full sweep, inventory routes and shared controls and track coverage by state. Group fixes by cause. Stop when scoped checks pass or a remaining issue is blocked. Avoid unrequested redesign cycles.
- **Build a new screen** — derive hierarchy, tokens and navigation from the closest existing screens. Stub only the states needed for the requested prototype. Keep production data separate.
- **Compare clients** — reproduce the same account, content, locale and state before comparing behavior or appearance. Keep platform-specific input and navigation conventions.

## Before touching code

Read the target project's guidance and inspect its theme, type scale, motion preferences, shared controls and one adjacent flow. Record what to preserve and the requested change. Prefer its tokens and accessible components. Treat the kit's values as fallbacks. Translate measurements into the platform's units. Keep authentication, role visibility, storage, analytics and external publishing within the authorized scope.

## Load only what applies

| Need | Read |
|---|---|
| Spacing, text, colors, dark mode, icons, tap areas | [Foundations](references/foundations.md) |
| Navigation, editing, sheets, feedback, copy, charts or checkout | [Flows](references/flows.md) |
| Touch feedback, interruptible drag, reduced motion | [Motion](references/motion.md) |
| iPhone feel, Apple HIG review, combining two apple-design skills, Liquid Glass | [Apple workflow](references/apple.md) and the relevant foundations or motion sections |
| Web, Flutter, iOS, cross-platform checks and optional test tools | [Verification](references/verification.md) |

For a request like “make it feel like iPhone”, work through structure, behavior and material in that order on the **same** component. A materials pass may conclude that an opaque surface is best. An installed skill is optional. Do not silently fetch dependencies, copy app assets or change a stack.

## Return evidence

Lead with the user-visible result. Include the path to try, measured before/after values where available, states and devices tested, and anything still unverified. Prioritize blocked tasks or exposed data, then mistakes and lost state, then visual details. Report untested steps honestly. Keep real identities, tokens and private page contents out of reports and fixtures.
