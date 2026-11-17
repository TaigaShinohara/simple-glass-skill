# Compose レシピ（きっかけ v1.3.0 実証済み）

## 面のグラデーション（Compose）

全ての面は単色で塗らず `Brush.verticalGradient` で「やんわりグラデ」を入れる（上→下・同系色のみ・段差は不透明度 約8pt、SKILL.md が正本）。例：読み物ガラス＝ `Brush.verticalGradient(listOf(Color.White.copy(alpha = 0.62f), Color.White.copy(alpha = 0.54f)))`、ダークは 0.19f→0.13f。飾り 0.44→0.36／ダーク 0.09→0.05、重ね 0.88→0.84／0.34→0.30、入力 0.86→0.82／0.22→0.18。役割色ベタは上に白8%・下に黒4%を混ぜた2色のグラデにする。コントラストは一番薄い下端で担保する。下記 glass() の単色 background は、このグラデ版に置き換えて使う。

## 共通パーツ

```kotlin
fun Modifier.glass(radius: Int, color: Color): Modifier {
    val shape = RoundedCornerShape(radius.dp)
    return this.clip(shape).background(color)
        .border(1.dp, Brush.verticalGradient(listOf(Palette.GlassHi, Palette.GlassLo)), shape)
}

@Composable
fun AppBackground() {
    Box(Modifier.fillMaxSize().background(
        Brush.verticalGradient(listOf(Palette.Paper, Palette.PinkBg, Palette.SkyBg)))) {
        // ぼけた色の光（最大4つ、ブランド色から）
        Box(Modifier.size(340.dp).offset(x = (-90).dp, y = (-70).dp).blur(70.dp)
            .background(Palette.BlobA, RoundedCornerShape(999.dp)))
        // …位置と色を変えて配置
    }
}
```

## 置き換え手順

1. ルートの Surface を透明にし、`Box { AppBackground(); App() }` で全画面の背後に土台を敷く。Scaffold の containerColor も透明にする。
2. カード類の `.clip(...).background(不透明色)` を `.glass(radius, ガラス色)` に置き換える。無色カードは GlassCard（白40%/7%）、選択中などの色付き面は淡色ティントをそのまま渡す。
3. **テキストが乗るカードは GlassReading を使う**（白58%/16%、2026-11-17追加・同日透け感アップで58%へ更新）。飾りだけの面は GlassCard のまま。Palette に GlassReading を追加し、applyDark で切り替える。
4. Palette に GlassHi/GlassLo/GlassCard/GlassReading/Blob 色を持ち、applyDark でダーク値を切り替える。
5. チップ（小さいピル）は淡色ベタのままでよい。主要ボタンはブランド色ベタを維持。

## パーツ別の面の選び方（Compose）

パーツごとの詳細は parts.md。Composeでは面を Palette のトークンでしか選ばない：

- 飾りガラス = GlassCard（40%/7%）
- 読み物ガラス = GlassReading（58%/16%）— カード／リスト行／トップバー／タブバー／セグメント外枠／スイッチOFF軌道など。Composeには backdrop blur が無いため、透け感は背景の光のぼかし（60〜80dp）と彩度で作り、面の薄さだけで作らない
- 重ね面 = GlassOverlay（86%/32%相当）— ダイアログ／ボトムシート／メニュー。暗幕は黒30〜40%
- 入力面 = GlassField（84%/20%＋紙色寄せ）— 入力欄／検索バー
- ベタ = 役割色／淡色ティント — 主ボタン／FAB／選択中チップ・セグメント／ONスイッチ／バッジ／トースト

## スタイルトークン（Compose）

完成形の既定値は quality.md が正本。Composeでは次をトークンとして置く：余白スケール 4/8/12/16/24/32、画面マージン 20、カード内 16〜20、セクション間 24〜32。文字はタイトル 24〜28 bold／見出し 18〜20 bold／本文 14〜16／補助 12.5〜14 の4種まで、行間は本文 1.6。角丸は 28/24/20/16/全丸 のみ。色配分は地7割・ティント2割・役割色ベタ1割を目安にする。

## 読みやすさ（Compose）

- 本文・補助のコントラストは背景に対して 4.5:1 以上（大きな文字は 3:1 以上）。満たさない場合は GlassReading の不透明度を上げてでも満たす。
- 補助文字：ライト #554D44／ダーク #D8CFC2。本文は不透明固定。本文 14sp 以上、補助 12.5sp 以上・細字なし、行間 1.6 目安。

## 注意

- `Modifier.blur` は要素自体をぼかす。背景の光（装飾図形）に使うのは正しいが、カード本体には使わない（中身までぼける）。
- Android の本物の backdrop blur は標準Composeに無い。土台の光＋半透明面＋縁ハイライトの組み合わせで質感を作るのが本レシピの割り切り。
