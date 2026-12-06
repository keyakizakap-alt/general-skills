---
name: app-design-foundation
description: 新しいWebアプリ・iOS/Androidアプリ・ハッカソン作品のデザインの土台を、作り始める前に用意する。スタイルの方向（5つのレバーと8系統）を決め、DESIGN.md を埋め、W3C DTCG 形式の3層トークン（ライト/ダーク）を作ってコントラストを検査し、CSS 変数に変換し、部品の8状態と空・エラー・読み込み中の画面を描き、WCAG 2.2 AA・Core Web Vitals・プラットフォーム別基準で出荷前に確かめる。3方向を切り替えられる見本帳（HTML）と変換・検査スクリプトを同梱。「デザインの基盤を作って」「デザインシステムを用意して」「トークンを作って」「DESIGN.md を書いて」「ダークモード対応の配色を決めて」「アプリのUIの土台を整えて」「状態設計をして」といった依頼で使う。Use when setting up the design foundation (direction, DESIGN.md, DTCG tokens, states, quality gates) for a new app before building screens.
---

# app-design-foundation

アプリの画面を作る前に、見た目と操作の決定を1か所に固定する。決めていない箇所はフレームワークやAIの既定値で埋まり、どのアプリも似た見た目になる。

このスキルは「土台」を扱う。AIっぽさの兆候の検査と直し方は `anti-ai-look`、実装から検証までの進め方は `ryo-product-delivery` に任せる。

## 0. 対象と深さ

| 依頼 | やること |
|---|---|
| 新規アプリ・ハッカソン作品 | 1〜6をすべて |
| 既存アプリにダークモードやトークンを入れる | 既存の色・書体・余白を棚卸ししてから 3〜4、6 |
| 画面1枚・試作 | 1（方向）と 5（状態）だけ。トークンは CSS 変数を数個 |

既存のデザインやブランド規定がある場合は、それを primitive 層に写し、方向は変えない。

## 1. 方向を決める

`references/style-directions.md` の5つのレバー（グリッド・書体の対比・配色の比率・形・質感と動き）に具体的な値を入れる。
対象に合う王道の系統を1つ選び、レバーを1つだけ別の系統から借りる。
書体は2系統まで、選んだ理由を書く。紫〜青のグラデーション、同じ形のカードの反復、中央ヒーロー＋ボタン2つを既定で選ばない。

迷ったら同梱の3方向（計器・紙面・手触り）のどれかから始め、レバーを1つ以上変える。`assets/specimen.html` を開くと、3方向×ライト/ダークを切り替えて見比べられる（同じフォルダの `assets/tokens.css` を読む）。

## 2. DESIGN.md を埋める

`assets/DESIGN.template.md` をリポジトリ直下に `DESIGN.md` としてコピーし、埋める。空欄は推論で埋めて「推定」と書く。質問で止めない。
利用者に確認するのは「参照点・質感・主役」の3つだけでよい。

## 3. トークンを作る

`references/tokens.md` に従い、primitive → semantic → component の3層で作る（W3C DTCG Format Module 2025.10）。

1. `assets/tokens/` から近い方向の `*.light.tokens.json` と `*.dark.tokens.json` をコピーし、primitive の値と semantic の割り当てを書き換える。
2. コントラストを検査する。不合格が0になるまで直す。
   ```bash
   python3 scripts/check_contrast.py <トークンのフォルダ>
   ```
3. CSS 変数に変換する。
   ```bash
   python3 scripts/build_tokens.py <light.json> <dark.json> --selector ':root' -o src/styles/tokens.css
   ```
4. 部品は `--color-*`（semantic）と `--button-*` などの部品層だけを読む。`--p-*`（primitive）と色コードを部品に直書きしない。

プラットフォームごとのタップ領域・本文サイズ・ナビゲーションは `references/platforms.md`。iOS と Android で見た目を1つに揃えず、各OSの作法に従う。

## 4. 動き・文言・和文・アイコンを決める

`references/motion-and-writing.md` から、motion トークンの使い分け、ボタンとエラーの文言の型、和文の行間と改行、アイコンセットの揃え方を `DESIGN.md` に書く。

## 5. 状態を描く

`references/states.md` に従い、実装の前に次を描く。

- 部品の8状態: default / hover / pressed / focus-visible / disabled / loading / empty / error
- 画面の状態: 空（初回・0件）、読み込み中（最終寸法のスケルトン）、エラー（入力を残し、次の行動を示す）、オフライン、権限なし
- 破壊的な操作: 取り消せるものは確認ダイアログより取り消しトースト
- フォーム: 常に見えるラベル、再入力をさせない、認証で記憶や計算を強いない

見本帳の 05〜06 節が実例になる。

## 6. 出荷前に確かめる

`references/quality-gates.md` の表で確かめ、結果を `DESIGN.md` の「品質ゲート」に記録する。

- コントラスト（`check_contrast.py`）、タップ領域、フォーカスの見え方と隠れ、`prefers-reduced-motion`
- PC幅・スマホ幅・ダークのスクリーンショット（Webフォント読み込み後）
- anti-ai-look の `check_ui.py` で兆候の重なりを確認
- 実測できる段階で LCP 2.5秒 / INP 200ms / CLS 0.1
- 出荷後に見る指標を `references/cx-metrics.md` の HEART から2つまで決める

## ファイルを書けない・コードを実行できない環境

claude.ai のチャットなどでは、次の順に成果物として出力する。

1. `DESIGN.md` の本文（`assets/DESIGN.template.md` を埋めたもの）
2. トークン JSON（ライト・ダーク）と、それを変換した CSS 変数の一覧
3. semantic の色の組ごとのコントラスト比（計算式: 相対輝度 L1, L2 で (L1+0.05)/(L2+0.05)）
4. 状態の表（`references/states.md` の形）

スクリプトの検査をしていない項目は「未実行」と書く。

## 腐る情報

プラットフォームの数値、WCAG の番号、ブラウザ対応、Material や Apple の仕様は `references/sources.md` に出典と参照日をまとめた。使う前に公式の最新版を確認し、変わっていたら `references/sources.md` と該当の参照ファイルを直す。

## 報告

```
## デザイン基盤: <アプリ名>
- 方向: <王道の系統> ＋ <外したレバー>（書体: <見出し> / <本文>、理由: <1文>）
- 作ったもの: DESIGN.md / tokens（light・dark）/ tokens.css / 状態の表
- 検査: コントラスト <合格 N 組 / 不合格 M 組> / スクリーンショット <PC・スマホ・ダーク> / check_ui.py <重なり N 種類>
- 推定で埋めた項目: <項目>
- 未実行・未確認: <項目と理由>
```
