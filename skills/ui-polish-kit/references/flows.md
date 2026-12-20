# Flows that survive navigation

Choose the section for the actual task. Preserve permissions and user intent throughout.

## Navigation and dense lists

- Keep frequent destinations visible and the selected tab stable. On a long reading path a collapsing header may help. Restore it on upward intent or focus, avoid jitter at reversal, and avoid hiding the only way out.
- Store filters, query, tab and a scroll anchor by route and account. Open item 20, return, insert a new item above it and repeat. Restore the same item and offset even if order has shifted. A deliberate filter change may reset position.
- Place a primary action where it is reachable. Check the last row with sticky navigation and the software keyboard. Reserve actual occupied space including the safe inset once. Keep tab selection, focus, scroll position and the back stack separate.
- Show common decisions first. Use a short row of choices for a small set, a compact list with checkmarks for longer labels, and search for a large set. Prefer one selected value to a column of full-width confirmation buttons. Expose selected, pressed and unavailable states separately. A modal owns focus and input, including taps over any visible tab bar. Restore focus to its trigger.

## Example — two entry points, one editor

A book club offers “Add portrait” in a public member list and a second portrait editor under settings. Find which state, validation and upload lifecycle each owns. If permissions and audience match, retain a single editor with distinct entry points.

1. Remove the duplicate settings row. From the list, show **Add portrait** or **Change portrait** after the saved state resolves. Push the canonical editor and keep the list underneath. Route the old URL before matching dynamic IDs and provide a safe destination when there is no history.
2. Distinguish loading, absent, failed to load, saved, draft, removal and unchanged values. Never convert a failed fetch into a persisted deletion. Preserve other photo fields and data scopes. Changing one field must leave other photos untouched.
3. Verify choose, crop, replace, cancel, failed upload, reconnect, double save and back. On success return to the originating filter and reflect the saved value. On cancel keep the prior record. Clean up abandoned drafts according to the existing storage contract.
4. If a field is optional, make clearing and audience explicit. Only show a non-empty value to permitted readers. Changing a hint cannot grant access. Test another account and a signed-out deep link.

## Forms and words

Use one input per row except tightly bound values. Keep persistent labels, optional or required markers with accessible semantics, and errors attached to the field. Preserve drafts and keyboard focus between steps. Select an appropriate input type, keyboard action and autofill hint. Validate at a useful time, preserve the user's typing and focus the first invalid field after submit. Disable double submit. Offer a recovery path after failure.

Use the product's locale and tone. Prefer a concrete action and consequence over “OK”. Match terminology across navigation, alerts and accessible names. In Korean distinguish first registration (사진 등록), replacement (사진 변경) and editing multiple values (프로필 수정). “저장하지 못했습니다. 연결을 확인한 뒤 다시 시도해 주세요.” gives a recovery step when the cause is known. Add helper text only for a genuine constraint such as visibility, cost or expiry.

## Feedback and safety

- Reserve the final layout during loading. Render distinct empty, filtered-empty, offline, permission-denied, error-with-retry and partial states. Keep old content during refresh where safe. Use measured progress or completed stages. Avoid invented percentages.
- Request device access when the user invokes the feature. Explain why and provide a path if denied. Avoid permissions for optional decoration.
- Announce completion without covering the next control. Undo reversible removal at the same index, including removal of the final row. Scope undo to the original account. Explain irreversible loss before committing. Verify retry does not submit twice.
- Treat accepted, pending, failed and rolled back as distinct when saving in the background. Test missing or stale server data.

## Only when already in scope

**Analytics** — lead with the metric and time range that answer the user's question. Label important values, include units, directions and a text/table alternative. Make details available by touch and keyboard. Match chart scales for comparisons. Avoid inferring causation from a trend.

**Commerce** — show quantity, unit, fees, shipping, discounts and final total before commitment. Use concrete delivery dates when supported, expose variant availability and preserve selections on back. Where guest checkout exists, keep it discoverable. For subscriptions disclose billing frequency, renewal, cancellation, trial terms and restore purchases where applicable. Verify current platform and region rules for the actual product before advising on payment rails. Avoid fabricated social proof, pressure tactics and unrequested monetization.
