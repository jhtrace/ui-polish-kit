import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

import 'support/ui_polish.dart';

void main() {
  testPolishCases('save action', (tester, variant) async {
    var saves = 0;
    const save = Key('save');
    await tester.pumpWidget(
      MediaQuery.fromView(
        view: tester.view,
        child: Directionality(
          textDirection: TextDirection.ltr,
          child: Center(
            child: SizedBox(
              width: 120,
              height: 56,
              child: GestureDetector(
                key: save,
                behavior: HitTestBehavior.opaque,
                onTap: () => saves++,
                child: const Center(child: Text('Save')),
              ),
            ),
          ),
        ),
      ),
    );
    final button = find.byKey(save);
    final context = tester.element(button);
    expect(MediaQuery.sizeOf(context), variant.size);
    expect(MediaQuery.disableAnimationsOf(context), variant.reduce);
    expect(MediaQuery.textScalerOf(context).scale(10), 10 * variant.scale);
    expect(
      MediaQuery.platformBrightnessOf(context) == Brightness.dark,
      variant.dark,
    );
    expectTargetBox(tester, button);
    await tester.tapAt(tester.getTopLeft(button) + const Offset(6, 8));
    await tester.pump();
    expect(saves, 1);
  });
}
