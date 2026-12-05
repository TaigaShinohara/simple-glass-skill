# Android Jetpack Compose レシピ

数値は tokens.md が正本。コードは**構文確認用の雛形**で、実機・実ビルドでの検証は各プロジェクト側で行う（報告の「未確認」に書く）。

## 重要な制約

- **`Modifier.blur` は Android 12（API 31）以上でしか効かない。** 未満では光が硬い円のまま表示される。minSdk が31未満なら、土台の光を「あらかじめぼかした画像（radial gradient）」で作る：`Brush.radialGradient(listOf(光色, 光色.copy(alpha = 0f)))` を使えば API に依存せずぼけた光になる（推奨）。
- Compose標準には**背景のぼかし（backdrop blur）が無い**。透け感は「土台の光＋半透明面＋ふち」で作る。面を薄くして透け感を稼がない。
- ダークの面は白の下に墨の下敷きを敷く（tokens.md §1）。

## Palette（トークンの置き場。値は tokens.md から転記）

```kotlin
object Palette {
    // 上端・下端を分けて持つ。ライト/ダークは isDark で切り替える
    class Surface(val top: Float, val bottom: Float, val under: Float = 0f)
    var isDark by mutableStateOf(false)
    val Reading get() = if (isDark) Surface(.19f, .13f, .30f) else Surface(.62f, .54f)
    val Deco    get() = if (isDark) Surface(.09f, .05f)       else Surface(.44f, .36f)
    val Overlay get() = if (isDark) Surface(.34f, .30f, .50f) else Surface(.88f, .84f)
    val Field   get() = if (isDark) Surface(.22f, .18f, .30f) else Surface(.86f, .82f)
    val EdgeHi get() = Color.White.copy(alpha = if (isDark) .38f else .75f)
    val EdgeLo get() = Color.White.copy(alpha = if (isDark) .06f else .15f)
    val Hairline get() = if (isDark) Color.Transparent else Color.Black.copy(alpha = .07f)
}
```

## 面（グラデ・下敷き・ふち・輪郭）

```kotlin
fun Modifier.glass(radius: Dp, s: Palette.Surface): Modifier {
    val shape = RoundedCornerShape(radius)
    return this
        .clip(shape)
        .background(Color.Black.copy(alpha = s.under))                       // ダークの墨の下敷き（ライトは0）
        .background(Brush.verticalGradient(listOf(
            Color.White.copy(alpha = s.top), Color.White.copy(alpha = s.bottom))))
        .border(1.dp, Brush.verticalGradient(listOf(Palette.EdgeHi, Palette.EdgeLo)), shape)
        .border(0.5.dp, Palette.Hairline, shape)                              // ライトの分離用の細い輪郭
}
// 使い方: Modifier.glass(24.dp, Palette.Reading)
```

役割色ベタは上に白8%・下に黒4%を混ぜた2色の `verticalGradient`。文字色は `contrast.py solid --pick` で決めた値を使う（白固定にしない）。

## 土台

```kotlin
@Composable
fun AppBackground(content: @Composable () -> Unit) {
    Box(Modifier.fillMaxSize().background(
        Brush.verticalGradient(listOf(Palette.Paper, Palette.Paper2, Palette.Paper3)))) {
        Glow(Palette.BlobA, size = 340.dp, x = (-90).dp, y = (-70).dp)   // 左上：主役色
        Glow(Palette.BlobB, size = 320.dp, x = 140.dp,  y = 520.dp)      // 右下：副色
        Glow(Palette.BlobC, size = 300.dp, x = 40.dp,   y = 640.dp)      // 中央下：3色目
        content()
    }
}
@Composable
fun Glow(color: Color, size: Dp, x: Dp, y: Dp) =
    Box(Modifier.offset(x, y).size(size).background(
        Brush.radialGradient(listOf(color, color.copy(alpha = 0f))), CircleShape))   // API非依存
```

Paper / Paper2 / Paper3 / BlobA〜C は Palette にライト・ダーク別の値で持つ（ダークは深い光。tokens.md §2・§4）。

## 置き換え手順

1. ルートの Surface／Scaffold の containerColor を透明にし、`AppBackground { App() }` で背後に土台を敷く。
2. 不透明背景のカード類を `.glass(radius, Palette.Reading)`（文字が乗る）／`Palette.Deco`（文字なし）に置き換える。
3. ダイアログ／シート／メニューは `Palette.Overlay` ＋暗幕（黒35%）。入力欄は `Palette.Field`。
4. 主ボタン・FAB・選択中・バッジはベタ。parts.md に従う。

## アクセシビリティ・性能

- 当たり判定は 48dp 以上（`minimumInteractiveComponentSize`）。
- 文字は sp で指定し、大きい文字設定でレイアウトが崩れないか確認する。
- 長いリストの行（`LazyColumn` の item）に `glass()` を付けない。面なし＋縁か、不透明の淡色面にする（quality.md §5）。
