# デザイントークンの作り方

トークンは「見た目の決定を1か所に置く」ための名前。部品のコードに色コードや px を直書きしない。

## 3層

| 層 | 役割 | 例 | CSS 変数（`build_tokens.py` の出力） |
|---|---|---|---|
| primitive（生の値） | 文脈のない値。部品から直接使わない | `primitive.color.grey.900 = #131517` | `--p-color-grey-900` |
| semantic（役割） | primitive を参照する役割名。ライト/ダークはこの層で切り替える | `semantic.color.text.primary = {primitive.color.grey.900}` | `--color-text-primary` |
| component（部品） | semantic を参照する部品専用の名前 | `component.button.primary.bg = {semantic.color.accent.fill}` | `--button-primary-bg` |

形式は W3C Design Tokens Community Group の Format Module 2025.10（初の安定版、2025年10月28日）[6]。要点:

- トークンは `$value` を持つ。型は `$type`（`color` `dimension` `duration` `cubicBezier` `fontFamily` など）。親グループの `$type` を子が継承する。
- 参照は `"{group.token}"` と書く。
- 色の `$value` はオブジェクト: `{"colorSpace": "srgb", "components": [r, g, b], "hex": "#RRGGBB"}`。
- 寸法と時間もオブジェクト: `{"value": 16, "unit": "px"}`、`{"value": 200, "unit": "ms"}`。
- ライト/ダークのような切り替えは、モードごとに別ファイルにする（同梱の見本は `<方向>.light.tokens.json` と `<方向>.dark.tokens.json`）。複数ファイルの組み合わせ方は同じく 2025.10 の Resolver Module で定義されている[6]。

## semantic の色の最小セット

この13個があれば、たいていの画面は組める。増やすのは、この中で表せない役割が出たときだけ。

| 名前 | 用途 | コントラストの基準 |
|---|---|---|
| `bg.canvas` | 画面の地 | — |
| `bg.surface` | 一段上の面（入力欄の無効時、バナー） | — |
| `bg.sunken` | 一段下の面（コードや表の地） | — |
| `text.primary` | 本文・見出し | canvas と surface に 4.5:1 |
| `text.secondary` | 補足・メタ情報 | canvas と surface に 4.5:1 |
| `text.on-accent` | アクセント色の上の文字 | accent.fill に 4.5:1 |
| `border.rule` | 区切り線（装飾） | なし（情報を持たない線に限る） |
| `border.strong` | 入力欄・ボタンの枠など、部品の境界 | canvas に 3:1（1.4.11） |
| `accent.fill` | 主ボタンの面 | — |
| `accent.text` | リンク・強調文字 | canvas と surface に 4.5:1 |
| `focus.ring` | キーボードフォーカスの輪 | canvas と surface に 3:1 |
| `status.danger` | エラー | canvas と surface に 4.5:1 |
| `status.success` | 成功 | canvas に 4.5:1 |

`scripts/check_contrast.py` が、トークンファイルの `$extensions["app-design-foundation"].contrastPairs` に書いた組を検査する。

## 余白・角丸・線・影

- 余白: `4 / 8 / 12 / 16 / 24 / 32 / 48 / 64`（8の倍数＋補助の4と12）。関係の近いものほど狭く、遠いものほど広く。
- 部品の目安: ボタン 縦12・横24、リスト行 縦12・横16、セクション間 48〜64、画面端 16（スマホ）/ 24〜48（PC）。
- 角丸・線・影: 区切りに使うのは1つだけ（anti-ai-look の「形」の決定）。`radius.control`（ボタン・入力欄）と `radius.surface`（面）の2つに絞る。
- 影はダークで見えなくなる。ダークでは線（`border.strong`）か面の明度差で奥行きを出す。

## ダークモード

- 白黒反転にしない。地は彩度を落とした濃い色（純黒 `#000` は避ける）、アクセントは明度を上げる。
- 面の段差は「上の面ほど明るく」。canvas < surface の順にする。
- CSS では `color-scheme: light dark` と `light-dark()` 関数が使える。`light-dark()` は Baseline Widely available（2024年5月から主要ブラウザで利用可）[7]。同梱の `build_tokens.py` は `[data-theme]` と `prefers-color-scheme` の両方に出すので、利用者が手動で切り替えるUIも作れる。

## 動き（motion）のトークン

| 名前 | 値 | 用途 |
|---|---|---|
| `motion.duration.instant` | 100ms | 押下・色の変化 |
| `motion.duration.short` | 200ms | トースト、小さな表示切り替え |
| `motion.duration.medium` | 300ms | パネル・シートの出入り |
| `motion.duration.long` | 500ms | 画面遷移（多用しない） |
| `motion.easing.standard` | `cubic-bezier(0.2, 0, 0, 1)` | 画面内の移動 |
| `motion.easing.enter` | `cubic-bezier(0.05, 0.7, 0.1, 1)` | 入ってくる要素 |
| `motion.easing.exit` | `cubic-bezier(0.3, 0, 0.8, 0.15)` | 出ていく要素 |

時間の段階とイージングの値は Material Design 3 の motion トークン（standard / emphasized decelerate / emphasized accelerate）に合わせた[8]。詳しい使い分けは `references/motion-and-writing.md`。

## 変換と運用

1. 方向（`references/style-directions.md`）を決め、`assets/tokens/` の見本を1組コピーして値を書き換える。
2. `python3 scripts/check_contrast.py <トークンのフォルダ>` で全組合格を確かめる。
3. `python3 scripts/build_tokens.py <フォルダ> -o tokens.css`（1組だけなら `build_tokens.py light.json dark.json --selector ':root'`）。
4. Tailwind v4 を使う場合は、生成した `--color-*` を `@theme` で参照する。Style Dictionary などのツールを使う場合も、入力は同じ JSON でよい。
5. Figma Variables と同期するときは、Figma 側のコレクション名を primitive / semantic / component に合わせる。
