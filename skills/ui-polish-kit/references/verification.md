# Verify the actual user path

## Make a small test contract

Write down the entry point, starting state, action, expected destination, back result, data that must stay untouched and observable evidence. Start from the baseline. When comparing two clients, use deterministic test accounts, fixtures, clocks and feature flags. Never use production writes just to check a layout.

| Risk | Exercise | Evidence to keep |
|---|---|---|
| Small viewport | 320×568, 390×844, landscape and a wide layout when supported | No unintended sideways scroll, action reachable, no clipped localized errors |
| Type and theme | Default and large text, light and dark, long strings and empty data | Labels stay paired, reading order and contrast remain usable |
| Input | Touch the center and edge, tab, Shift+Tab, Enter/Space where appropriate, Escape, on-screen keyboard, back | Correct control fires once, focus is visible and restored |
| Motion and glass | Interrupt, reverse or cancel, enable reduced motion, force solid material, change contrast | Same final state and actions with every preference |
| Data | Loading, delayed partial data, empty, offline, validation failure, retry, success, other account | No draft loss, false success, duplicate writes or leaked values |
| Parity | Same route, wording, roles, disabled states, gestures, screenshots and navigation result | Distinguish expected native differences from regressions |

Wait for actual readiness (fonts + target state + final layout). A timer alone can turn a late field into a false regression. If a comparison fails, keep the original evidence, isolate timing, reproduce after readiness, and check whether a visible layout jump still needs attention. Do not raise baselines to make a test pass.

## Web

Follow the host's test runner first. Prefer native controls, persistent labels, proper tab semantics, keyboard access and focus restoration. Check safe-area insets and the visual viewport with the software keyboard. On iOS, inputs smaller than 16 CSS px may invite focus zoom. Keep user zoom available.

The optional [Python runner](../scripts/check_web.py) measures a read-only route in separate fresh contexts with [measure.js](../scripts/measure.js). Use a trusted test URL and assets only. Opening a URL executes the page's own code. Use a selector that becomes visible **after** your data has settled. From the skill folder with Python 3.10+ and Playwright installed:

```sh
python3 scripts/check_web.py http://127.0.0.1:4173/search --ready '[data-ready=true]' --reduce
python3 scripts/check_web.py http://127.0.0.1:4173/search --theme dark --size 390x844 --size 844x390 --target 44 --gap 8 --min-font 12 --strict
```

Use `--scope main` to measure a subtree. Document overflow remains global. For an authenticated test flow, use the existing test harness with its test account, no secrets on the command line. In Playwright for Node read the script relative to the installed skill once, then pass its contents to the page:

```js
const measure = await fs.readFile(path.join(skillDir, 'scripts/measure.js'), 'utf8')
await page.getByRole('heading', { name: 'Results' }).waitFor()
const report = await page.evaluate(measure, { scope: 'main', target: 48, minFont: 12, gap: 8 })
```

Here `fs` is `node:fs/promises`. Default output is JSON for 320×568 and 390×844, light and dark. Exit code 1 indicates findings with `--strict`. Code 2 indicates invalid options or a run failure. The report avoids form values, text, URLs and IDs. Check counts before interpreting a clean result.

- Measurements flag small boxes, neighboring sibling gaps, overlap, small type, simple name and keyboard candidates, clipped text, document overflow and flat sRGB text contrast. This is a shortlist for manual review. Inline links, segment boundaries and custom targets may have legitimate exceptions.
- It samples rendered DOM boxes, including offscreen rows. It cannot infer hit slop, actual action success, pseudo-element targets, the full accessibility tree, shadow DOM, iframes, canvas text, overlays or third-party renderers such as Flutter CanvasKit. Unsupported contrast cases include images, filters, translucent surfaces and empty backgrounds. Review these visually. Contrast counts cover direct text elements, not every glyph. Automated checks do not establish accessibility conformance.
- Emulated preferences describe requested conditions. Verify the product adopted them. WebKit testing on a desktop cannot establish physical iPhone behavior.

## Flutter

Keep the actual route tree, inherited themes and text scaling in the harness. Use Flexible or Wrap for constrained rows and a scrollable layout for long forms. Avoid clipping, shrinking or globally disabling font scaling to hide overflow. Use Semantics or labeled framework controls, SafeArea and the keyboard view inset once. Give different tabs distinct storage keys where appropriate. Check the correct navigator when closing a nested sheet.

The optional [widget test helper](../assets/ui_polish.dart) belongs in the target's test folder. Its four cases set size, text scale, brightness and disableAnimations individually and restore overrides. Supply additional cases for device insets, the keyboard and supported combinations. Example inside the test's `main()` with your own fixture and finder:

```dart
testPolishCases('edit from directory', (tester, variant) async {
  await tester.pumpWidget(buildAppWithFixtures());
  final edit = find.byKey(const Key('edit'));
  expectTargetBox(tester, edit);
  await tester.tap(edit);
  await tester.pumpAndSettle();
  expect(find.text('Save changes'), findsOneWidget);
});
```

For indefinite animations, wait for the specific state with a bounded pump loop. Use Flutter's accessibility guidelines (e.g. `androidTapTargetGuideline`, `iOSTapTargetGuideline` and `labeledTapTargetGuideline`) with semantics enabled. Run `flutter analyze` and relevant `flutter test` cases. State whether you tested a device, a widget harness or a browser build.

## SwiftUI / UIKit and other stacks

Use the existing preview, test and device tooling. Run VoiceOver navigation, a switch or keyboard path, landscape, larger content size categories, light/dark and Reduce Motion/Transparency. Check back gestures, interrupted sheets, layout with the keyboard, modal focus and scroll restoration. Prefer platform accessibility labels, traits, grouping and actions. Carry the same test contract to Android, React Native or another framework without introducing an extra UI stack.

## Result format

Report the smallest reproducible path, observed delta, tested clients/states and residual uncertainty. A useful example is “Search → third result → Back preserved the filter and scroll anchor at widths 320 and 390. The phone keyboard still needs a device check.” Keep screenshots limited to authorized sample content.
