# Simple Glass Skill

iOSの Liquid Glass に着想を得たガラス質感デザイン「Simple Glass」を、アプリ（Android Compose / iOS / Flutter）と Web に適用するための AI エージェント用スキルです。

「使うだけで完成形になる」ことを目的に、質感のレシピだけでなく、標準の土台・余白／文字／色配分の既定値・全25種のUIパーツ別レシピ・状態の定義・読みやすさの数値基準・納品前のクオリティゲートまでを、実証済みの数値で正本化しています。

## 特徴

- **ガラス面は5種だけ**：飾りガラス（白40%／ダーク7%）、読み物ガラス（58%／16%）、重ね面（86%／32%）、入力面（84%／20%）、ベタ。パーツごとに透過度を発明しない
- **読みやすさが数値で担保される**：本文・補助文字ともコントラスト 4.5:1 以上が最終ゲート。写真の上に重ねる面は「厚さ」で守る
- **やんわりグラデーション**：全ての面に上→下・同系色のみ・段差は不透明度 約8pt のグラデーションを入れ、平らなベタ塗りの安っぽさを消す
- **完成形の既定値**：余白スケール（4〜32）、文字は4階層まで、色配分は 地7・ティント2・ベタ1、角丸トークン
- **クオリティゲート12項目**：適用後に自己点検し、落ちたら直してから納品する運用まで含む
- **全25種のUIパーツ対応**：カード／リスト行／画像カード／入力欄／スイッチ／ダイアログ／タブバー／FAB／トースト など、面・角丸・状態をパーツ別に規定

## 構成

| ファイル | 内容 |
| --- | --- |
| `skills/simple_glass/SKILL.md` | スキル本体（核の4要素、数値の正本、失敗と対処、報告フォーマット） |
| `skills/simple_glass/references/parts.md` | UIパーツ別レシピ（全25種の面・角丸・状態） |
| `skills/simple_glass/references/quality.md` | 完成形の正本（標準土台、スタイル既定値、状態の完全性、クオリティゲート） |
| `skills/simple_glass/references/compose.md` | Android Jetpack Compose 実装レシピ |
| `skills/simple_glass/references/web.md` | Web / Space 実装レシピ（backdrop-filter） |
| `skills/simple_glass/skill.yaml` | Muse 用スキル定義 |
| `skills/simple_glass/agents/openai.yaml` | Codex 用インターフェース定義 |

## 使い方

スキル対応の AI エージェント（Claude / Codex 等）に `skills/simple_glass/` を読み込ませ、「Simple Glassで」「ガラスっぽく」など質感を指定してデザイン・実装を依頼するだけです。色の役割（何色が主役か）は対象プロジェクトのアート方針が正本で、本スキルは色の役割を決め直しません。

## 実証

Androidアプリ「きっかけ」v1.3.0 で全面適用し、実運用で調整を重ねた数値を正本化しています（2026-11-17、v1.1）。

## License

MIT License
