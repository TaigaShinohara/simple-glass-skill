# Web / Space レシピ

Webは本物の backdrop-filter が使えるので、Composeより実物に近づけられる。

```css
.glass {
  background: linear-gradient(180deg, color-mix(in srgb, white 44%, transparent), color-mix(in srgb, white 36%, transparent));
  -webkit-backdrop-filter: blur(24px) saturate(185%);
  backdrop-filter: blur(24px) saturate(185%);
  border: 1px solid transparent;
  border-image: linear-gradient(180deg, rgba(255,255,255,.75), rgba(255,255,255,.15)) 1;
  border-radius: 24px;
}
```

```css
/* テキストが乗る面は読み物ガラス（2026-11-17追加） */
.glass-reading {
  background: linear-gradient(180deg, color-mix(in srgb, white 62%, transparent), color-mix(in srgb, white 54%, transparent));
  -webkit-backdrop-filter: blur(24px) saturate(185%);
  backdrop-filter: blur(24px) saturate(185%);
  border: 1px solid transparent;
  border-image: linear-gradient(180deg, rgba(255,255,255,.75), rgba(255,255,255,.15)) 1;
  border-radius: 24px;
}
html[data-theme="dark"] .glass-reading {
  background: color-mix(in srgb, white 16%, transparent);
}
```

```css
/* 重ねて出す面（ダイアログ／シート／メニュー）と入力面（2026-11-17追加） */
.glass-overlay { background: linear-gradient(180deg, color-mix(in srgb, white 88%, transparent), color-mix(in srgb, white 84%, transparent)); -webkit-backdrop-filter: blur(24px) saturate(185%); backdrop-filter: blur(24px) saturate(185%); border-radius: 28px; }
html[data-theme="dark"] .glass-overlay { background: linear-gradient(180deg, color-mix(in srgb, white 34%, transparent), color-mix(in srgb, white 30%, transparent)); }
.glass-field { background: linear-gradient(180deg, color-mix(in srgb, white 86%, transparent), color-mix(in srgb, white 82%, transparent)); -webkit-backdrop-filter: blur(24px) saturate(185%); backdrop-filter: blur(24px) saturate(185%); border-radius: 999px; }
html[data-theme="dark"] .glass-field { background: linear-gradient(180deg, color-mix(in srgb, white 22%, transparent), color-mix(in srgb, white 18%, transparent)); }
/* やんわりグラデーション：全ての面は上→下・同系色のみ・段差は不透明度 約8pt まで（SKILL.md が正本）。
   役割色ベタは linear-gradient(180deg, color-mix(役割色, 白8%), color-mix(役割色, 黒4%)) の型で作る。
   ダークの .glass / .glass-reading も同じ段差で濃淡を作る（飾り 9→5%、読み物 19→13%）。 */
```

- 完成形の既定値（標準土台・余白・文字階層・色配分・状態・クオリティゲート）は quality.md が正本。Webでも CSS変数でトークン化する：余白 4/8/12/16/24/32、画面マージン 20px、文字はタイトル 24〜28／見出し 18〜20／本文 14〜16／補助 12.5〜14 の4種まで、角丸は 28/24/20/16/全丸 のみ。
- パーツごとの面・角丸・状態は parts.md が正本。CSSでは面を `.glass`（飾り）／`.glass-reading`（文字が乗る）／`.glass-overlay`（重ね面）／`.glass-field`（入力）とベタ（役割色・淡色ティント）の5種からしか選ばない。
- 土台：グラデーション＋ `filter: blur(70px)` の色円を絶対配置する（Compose版と同じ構図）。
- ダーク：面は白7%、ふちは白38%→6%。読み物ガラスはダーク白16%。
- 読みやすさ：本文・補助ともコントラスト 4.5:1 以上（大きな文字 3:1 以上）を最終ゲートとし、満たさなければ面の不透明度を上げる。補助文字はライト #554D44／ダーク #D8CFC2。本文 14px 以上・行間 1.6 目安。小さい文字のチップ類は淡色ベタにする。
- Space（MuseのWebアーティファクト）ではテーマ変数と併用し、`html[data-theme="dark"]` で数値を切り替える。
- backdrop-filter が効かない環境では透け感より読みやすさを優先する：読み物ガラス・重ね面・入力面は背景色だけでも分離が付く濃さを保ち、飾りガラス（40%）だけが薄い面として許される。
