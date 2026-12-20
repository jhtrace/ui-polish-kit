// Place in test/support/ui_polish.dart. Only depends on flutter_test.
import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

class PolishCase {
  const PolishCase(
    this.name,
    this.size, {
    this.dark = false,
    this.reduce = false,
    this.scale = 1,
  });

  final String name;
  final Size size;
  final bool dark;
  final bool reduce;
  final double scale;
}

const phoneCases = <PolishCase>[
  PolishCase('compact', Size(320, 568)),
  PolishCase('dark', Size(390, 844), dark: true),
  PolishCase('large type', Size(320, 568), scale: 2),
  PolishCase('landscape reduced motion', Size(844, 390), reduce: true),
];

/// Each variant gets a separate test. Build the app and exercise its actual
/// actions inside [run]. Add project-specific devices or insets as needed.
void testPolishCases(
  String name,
  Future<void> Function(WidgetTester tester, PolishCase variant) run, {
  List<PolishCase> cases = phoneCases,
}) {
  for (final variant in cases) {
    testWidgets('$name / ${variant.name}', (tester) async {
      final view = tester.view;
      final dispatcher = tester.platformDispatcher;
      addTearDown(() {
        view.resetDevicePixelRatio();
        view.resetPhysicalSize();
        dispatcher.clearTextScaleFactorTestValue();
        dispatcher.clearPlatformBrightnessTestValue();
        dispatcher.clearAccessibilityFeaturesTestValue();
      });
      view.devicePixelRatio = 1;
      view.physicalSize = variant.size;
      dispatcher.textScaleFactorTestValue = variant.scale;
      dispatcher.platformBrightnessTestValue = variant.dark
          ? Brightness.dark
          : Brightness.light;
      dispatcher.accessibilityFeaturesTestValue = FakeAccessibilityFeatures(
        disableAnimations: variant.reduce,
      );
      await run(tester, variant);
      expect(tester.takeException(), isNull);
    });
  }
}

/// Pass the padded interactive control, not the painting inside it.
/// Follow up with a tap and a state assertion to test actual hit behavior.
void expectTargetBox(
  WidgetTester tester,
  Finder target, {
  double minSize = 48,
}) {
  expect(target, findsOneWidget);
  final size = tester.getSize(target);
  expect(size.width, greaterThanOrEqualTo(minSize), reason: 'target width');
  expect(size.height, greaterThanOrEqualTo(minSize), reason: 'target height');
}
