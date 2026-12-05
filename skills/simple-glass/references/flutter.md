# Flutter レシピ

数値は tokens.md が正本。コードは**構文確認用の雛形**で、実機・実ビルドでの検証が必要（報告の「未確認」に書く）。

## 面（背景のぼかしが使える）

```dart
class Glass extends StatelessWidget {
  const Glass({super.key, required this.child, this.radius = 24, this.kind = GlassKind.reading});
  final Widget child; final double radius; final GlassKind kind;

  @override
  Widget build(BuildContext context) {
    final dark = Theme.of(context).brightness == Brightness.dark;
    final s = kind.spec(dark);                // (top, bottom, under) を tokens.md §1 から転記
    final shape = BorderRadius.circular(radius);
    return ClipRRect(
      borderRadius: shape,
      child: BackdropFilter(
        filter: ImageFilter.blur(sigmaX: 24, sigmaY: 24),   // 他の面の上でのみ有効
        child: DecoratedBox(
          decoration: BoxDecoration(
            borderRadius: shape,
            gradient: LinearGradient(begin: Alignment.topCenter, end: Alignment.bottomCenter,
              colors: [Colors.white.withOpacity(s.top), Colors.white.withOpacity(s.bottom)]),
            border: Border.all(color: Colors.white.withOpacity(dark ? .38 : .75), width: 1),
          ),
          child: DecoratedBox(
            decoration: BoxDecoration(borderRadius: shape, color: Colors.black.withOpacity(s.under)),
            child: child,
          ),
        ),
      ),
    );
  }
}
```

- 上の雛形は簡略版。ふちは**上→下のグラデ**にしたいので、実装時は `CustomPainter` か二重の `Container` で上辺明・下辺弱にする。ライトでは外側に黒7%の細い輪郭を足す。
- `BackdropFilter` は重い。同時に見える面は約6面まで。長い `ListView` の各行には付けず、不透明の淡色面にする（quality.md §5）。
- `sigma` は CSS の `blur(24px)`（標準偏差）と同じ尺度。見た目は `assets/sample-*.png` と見比べて確認する。
- OS の「透明度を下げる」に相当する設定は Flutter 標準では取りにくい。プラットフォームチャネルか独自の設定スイッチで、不透明の面に切り替えられるようにする。
- 土台は `DecoratedBox`（グラデ）＋ `ImageFiltered`（ぼかし）をかけた色円を `Stack` で置く。ダークは深い光。
- 当たり判定は iOS 44pt／Android 48dp 以上（`MaterialTapTargetSize` や `ConstrainedBox`）。
