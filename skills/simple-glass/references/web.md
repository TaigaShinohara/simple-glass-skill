# Web レシピ

数値は tokens.md が正本。**動作確認済みの完全な実装は `../assets/sample.html`**（ライト／ダーク、画像は `../assets/sample-*.png`）。コードを書くときはまずこれを土台にする。Webは本物の backdrop-filter が使えるので、モバイルより実物に近づけられる。

## 面の作り方（要点）

```css
.glass-reading {
  position: relative; isolation: isolate; border-radius: 24px;
  background: linear-gradient(180deg,
    color-mix(in srgb, white var(--read-t), transparent),
    color-mix(in srgb, white var(--read-b), transparent));        /* ダークは下に墨の下敷きを重ねる（sample.html） */
  -webkit-backdrop-filter: blur(24px) saturate(185%);
  backdrop-filter: blur(24px) saturate(185%);
  box-shadow: 0 0 0 1px var(--hair);                              /* ライトの外側の細い輪郭（黒7%）。ダークは transparent */
}
/* ふちハイライト：border-image は border-radius と両立せず角が四角く出るので使わない。 */
.glass-reading::before {
  content: ""; position: absolute; inset: 0; border-radius: inherit; padding: 1px; pointer-events: none;
  background: linear-gradient(180deg, var(--edge-hi), var(--edge-lo));
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor; mask-composite: exclude;
}
```

- 面は `.glass`（飾り）／`.glass-reading`／`.glass-overlay`／`.glass-field` とベタの5種。全てに `::before` のふちを付ける（重ね面・入力面も）。
- CSS変数は `--read-t` / `--read-b` のように上端・下端を分けて持ち、値は tokens.md から転記する。ライト／ダークは `:root[data-theme="dark"]` と、未指定時の `@media (prefers-color-scheme: dark)` の両方で切り替える。
- 土台：グラデーション＋ `filter: blur(70px)` の色円を絶対配置。**ダークは別の紙色・深い光**（tokens.md §2・§4）。

## 入れ子

- ガラスの中のガラスは禁止（SKILL.md）。入力面・重ね面を入れ子で使うときは内側の `backdrop-filter: none` にし、不透明寄りの背景色で作る。内側の backdrop-filter は親が境界になり、背景を拾わず濁る。

## フォールバックとアクセシビリティ（必須）

```css
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .glass-reading, .glass-overlay, .glass-field { background: var(--solid-read); }
}
@media (prefers-reduced-transparency: reduce) {
  .glass, .glass-reading, .glass-overlay, .glass-field { -webkit-backdrop-filter: none; backdrop-filter: none; }
  .glass-reading, .glass-overlay, .glass-field { background: var(--solid-read); }
}
@media (prefers-contrast: more) { /* 不透明の面＋文字色のふち */ }
@media (forced-colors: active)  { /* Canvas の面＋CanvasText の1px線 */ }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
```

`--solid-read` は面と紙色から作る不透明色で、コントラスト 4.5:1 を満たすこと（sample.html 参照）。飾りガラスだけは薄いままでよい。

## 性能

- 同時に見える blur 面は約6面まで。長いリスト・グリッドの行は blur 面にせず、不透明の淡色面＋縁にする。
- `backdrop-filter` の面を `transform` アニメーションの対象にしない。blur 半径を変えるアニメーションは禁止。
- 状態遷移は `transition` にプロパティを明示する（`all` 禁止。feel.md）。

## 注意

- macOS／iOS Safari では `-webkit-backdrop-filter` を併記する。
- `saturate(185%)` は背景の写真・ブランド色の彩度を上げる。写真が主役の面では値を下げ、コントラストゲートで確認する。
