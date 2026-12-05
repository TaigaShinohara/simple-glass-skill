# Simple Glass Skill

iOSの Liquid Glass に着想を得た半透明のガラス質感「Simple Glass」を、Android Compose／iOS SwiftUI／Flutter／Web に適用するための AI エージェント用スキルです。質感を**数値で再現可能**にし、**読みやすさをコントラスト比で担保**することを目的にしています。

## 特徴

- **ガラス面は5種だけ**：飾り／読み物／重ね／入力／ベタ。パーツごとに透過度を発明しない（数値は `references/tokens.md` に1か所だけ）
- **読みやすさを機械で検証**：`scripts/contrast.py` が、面×光の最悪値と、役割色ベタ上の文字（上端・下端）を測る。本文・補助 4.5:1 が最終ゲート
- **ライト／ダークを別設計**：ダークは深い光と墨の下敷きを使い、淡い光を流用して読めなくなる事故を防ぐ
- **動く見本つき**：`assets/sample.html`（角丸のふちハイライト、入れ子の扱い、アクセシビリティ設定のフォールバック込み）
- **全25種のUIパーツ**：面・角丸・状態をパーツ別に規定。入れ子のルールも明記
- **納品前のクオリティゲート12項目**、報告フォーマット、手触り（feel.md）つき

## できないこと・注意

- 色の役割・画面の狙い・情報設計は決めません（アート方針が正本）。
- 「誰が適用しても同じ見た目」にはなりません。保証するのは質感と可読性の再現性です。
- Compose／SwiftUI／Flutter のコードは構文確認用の雛形で、実機での検証は未実施です。Web は `assets/sample.html` をヘッドレスChromiumで描画して確認済みです。

## 構成

| パス | 内容 |
| --- | --- |
| `skills/simple-glass-ui-skill/SKILL.md` | スキル本体（核、進め方、禁止事項、報告フォーマット） |
| `skills/simple-glass-ui-skill/references/tokens.md` | 数値の正本（面・ふち・光・寸法・色・基準） |
| `skills/simple-glass-ui-skill/references/quality.md` | 土台、既定値、状態、クオリティゲート、性能の上限 |
| `skills/simple-glass-ui-skill/references/parts.md` | UIパーツ別レシピ（全25種） |
| `skills/simple-glass-ui-skill/references/{web,compose,ios,flutter}.md` | プラットフォーム別の実装 |
| `skills/simple-glass-ui-skill/references/feel.md` | 手触り（同心角丸・当たり判定・動き） |
| `skills/simple-glass-ui-skill/scripts/contrast.py` | コントラストのゲート検証（標準ライブラリのみ） |
| `skills/simple-glass-ui-skill/assets/` | 見本 `sample.html` とライト／ダークのスクリーンショット |
| `skills/simple-glass-ui-skill/skill.yaml` | Muse 用スキル定義 |
| `skills/simple-glass-ui-skill/agents/openai.yaml` | Codex 用インターフェース定義 |

## 使い方

Claude Code では、`skills/simple-glass-ui-skill/` を `~/.claude/skills/simple-glass-ui-skill/`（または対象プロジェクトの `.claude/skills/simple-glass-ui-skill/`）に置きます。他のエージェントでは `skills/simple-glass-ui-skill/` を読み込ませます。そのうえで「Simple Glassで」「ガラスっぽく」などと質感を指定して依頼します。

コントラストの検証例：

```bash
python3 skills/simple-glass-ui-skill/scripts/contrast.py audit --mode dark --paper '#1B1816' \
  --blobs '#6B283C,#233A5C,#423619' --text '#F3EDE4' --secondary '#D8CFC2'
python3 skills/simple-glass-ui-skill/scripts/contrast.py solid --color '#E8527F' --pick
```

## 実証

数値の原型は、Android アプリで全面適用して調整したものです。v1.3 で、ダーク設計・Web のふちハイライト・コントラスト検証を見直し、Web 見本で再確認しました。

## License

MIT License。`references/feel.md` は Make Interfaces Feel Better（Jakub Krehel、MIT License）の内容を翻訳・取捨選択して取り込んでいます。
