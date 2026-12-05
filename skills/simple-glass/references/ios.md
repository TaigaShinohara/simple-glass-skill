# iOS（SwiftUI）レシピ

数値は tokens.md が正本。コードは**構文確認用の雛形**で、実機・実ビルドでの検証が必要（報告の「未確認」に書く）。API 名は OS バージョンで変わるので、ビルドで確認する。

## 方針：システムを第一候補にする

- iOS 26 以降のナビゲーション・操作層（バー、ボタン、シート周辺）は、システムの Liquid Glass（`glassEffect` 系の API）を**まず使う**。自前で再現するのは、システムのAPIで足りない面と、iOS 25 以前をサポートする場合だけ。
- 自前再現するときは、`.ultraThinMaterial` などの Material をベースに、下のトークンで濃さとふちを補う。
- 「透明度を下げる」設定（`accessibilityReduceTransparency`）が有効なときは、不透明の面に切り替える。

## 自前再現の雛形

```swift
struct GlassSurface: ViewModifier {
    enum Kind { case reading, deco, overlay, field }
    var kind: Kind = .reading
    var radius: CGFloat = 24
    @Environment(\.colorScheme) private var scheme
    @Environment(\.accessibilityReduceTransparency) private var reduceTransparency

    // tokens.md §1 の値を転記（上端, 下端, 墨の下敷き）
    private var spec: (top: Double, bottom: Double, under: Double) {
        let dark = scheme == .dark
        switch kind {
        case .reading: return dark ? (0.19, 0.13, 0.30) : (0.62, 0.54, 0)
        case .deco:    return dark ? (0.09, 0.05, 0)    : (0.44, 0.36, 0)
        case .overlay: return dark ? (0.34, 0.30, 0.50) : (0.88, 0.84, 0)
        case .field:   return dark ? (0.22, 0.18, 0.30) : (0.86, 0.82, 0)
        }
    }
    func body(content: Content) -> some View {
        let shape = RoundedRectangle(cornerRadius: radius, style: .continuous)
        let dark = scheme == .dark
        content
            .background {
                if reduceTransparency {
                    shape.fill(dark ? Color(white: 0.16) : Color(white: 0.97))   // 不透明のフォールバック
                } else {
                    ZStack {
                        shape.fill(.ultraThinMaterial)
                        shape.fill(Color.black.opacity(spec.under))
                        shape.fill(LinearGradient(colors: [.white.opacity(spec.top), .white.opacity(spec.bottom)],
                                                  startPoint: .top, endPoint: .bottom))
                    }
                }
            }
            .overlay(shape.strokeBorder(LinearGradient(
                colors: [.white.opacity(dark ? 0.38 : 0.75), .white.opacity(dark ? 0.06 : 0.15)],
                startPoint: .top, endPoint: .bottom), lineWidth: 1))
            .overlay(shape.strokeBorder(dark ? Color.clear : Color.black.opacity(0.07), lineWidth: 0.5))
    }
}
extension View { func glass(_ kind: GlassSurface.Kind = .reading, radius: CGFloat = 24) -> some View { modifier(GlassSurface(kind: kind, radius: radius)) } }
```

- 角丸は `.continuous`（iOS の連続曲線）を使う。
- 土台は `LinearGradient` ＋ 色円（`Circle().fill(...).blur(radius: 70)`）。ダークは深い光（tokens.md §2）。
- 当たり判定は 44pt 以上（`frame(minWidth: 44, minHeight: 44)`＋`contentShape`）。Dynamic Type（`.font(.body)` 等）を使い、固定サイズにしない。
- 長いスクロールリストの行に Material を付けない（性能。quality.md §5）。
