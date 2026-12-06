# 出典（参照日 2026-12-06）

数値・仕様・提供状況はこのファイルの出典で確かめた。腐る情報なので、使う前に公式の最新版を見直す。

| 番号 | タイトル | URL | 種別 |
|---|---|---|---|
| [1] | Apple Developer — UI Design Dos and Don'ts（Formatting Content） | https://developer.apple.com/design/tips/ | 公式 |
| [2] | Material Design 3 — Accessibility（タップ領域 48dp）。今回は公式ページを直接確認できず、二次情報のみ | https://m3.material.io/foundations/designing/structure | 公式（未確認） |
| [3] | W3C — Web Content Accessibility Guidelines (WCAG) 2.2 | https://www.w3.org/TR/WCAG22/ | 公式 |
| [3b] | W3C WAI — What's New in WCAG 2.2 | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ | 公式 |
| [4] | MacRumors — Here's How the iOS 26.1 Transparency Toggle Changes Liquid Glass（2025-10-20） | https://www.macrumors.com/2025/10/20/ios-26-1-transparency-option-liquid-glass/ | 非公式 |
| [4b] | 9to5Mac — iOS 26.1 beta 4 adds new setting to tone down Liquid Glass transparency | https://9to5mac.com/2025/10/20/ios-26-1-beta-4-adds-new-setting-to-tone-down-liquid-glass-transparency/ | 非公式 |
| [5] | Android Developers — Material 3 Expressive design language（Wear OS） | https://developer.android.com/design/ui/wear/guides/get-started/design-language | 公式 |
| [6] | W3C Design Tokens Community Group — Design Tokens specification reaches first stable version（2025-10-28） | https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/ | 公式（Community Group） |
| [6b] | Design Tokens Format Module 2025.10 | https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/ | 公式（Community Group） |
| [7] | MDN — light-dark() | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark | 準公式 |
| [8] | material-components-android — Motion（duration・easing・spring トークン） | https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md | 公式（GitHub） |
| [9] | Nielsen Norman Group — 10 Usability Heuristics for User Interface Design | https://www.nngroup.com/articles/ten-usability-heuristics/ | 専門家 |
| [10] | web.dev — Defining the Core Web Vitals metrics thresholds | https://web.dev/articles/defining-core-web-vitals-thresholds | 公式 |
| [11] | web.dev — Interaction to Next Paint becomes a Core Web Vital on March 12 | https://web.dev/blog/inp-cwv-march-12 | 公式 |
| [12] | webclips — デザインスタイル完全ガイド 80選 | https://webclips.jp/design/styles/ | 非公式 |
| [13] | FASHIONSNAP — 50の主要デザインスタイル総まとめ（2026-04-06） | https://www.fashionsnap.com/article/2026-04-06/50-design-styles/ | 非公式 |
| [14] | Can I use — word-break: auto-phrase | https://caniuse.com/mdn-css_properties_word-break_auto-phrase | 非公式（互換性データ） |
| [15] | W3C — Requirements for Japanese Text Layout（日本語組版処理の要件） | https://www.w3.org/TR/jlreq/ | 公式 |
| [16] | Rodden, Hutchinson, Fu — Measuring the User Experience on a Large Scale（CHI 2010） | https://research.google.com/pubs/archive/36299.pdf | 一次情報（論文） |

[9] と [15] は今回の作業で本文を取得していない（広く参照される定番資料として掲載）。[2] は公式ページを確認できていないため、48dp の値は【未確認】扱い。

## 元資料の扱い

- `app_design_foundation.md`（2026-12-06、利用者提供）: 構成と大半の数値を採用した。誤り・未確認の4点は `references/platforms.md` の「訂正」表に記録した。元資料が挙げた二次情報の記事（CatDoes、UXCam など）は、公式で確認できた値だけを残した。
- `code_artifact.html`（利用者提供のスタイル横断レポート）: 5つのレバーと8系統、「王道＋1つ外す」、AIへの指示の書き換え表を `references/style-directions.md` に取り込んだ。系統の分類は非公式の整理であり、正解の一覧ではない。

## 食い違いと判断

- Liquid Glass の調整: 元資料は「超透明〜完全着色」と連続的に書いていたが、MacRumors と 9to5Mac の両方が「Clear / Tinted」の2択と報じている。新しく具体的な記述を採用した。
- フォーカスの見た目: 元資料の「2.4.11」は WCAG 2.2 本文で 2.4.11 = Focus Not Obscured (Minimum)、2.4.13 = Focus Appearance（AAA）と確認できたため訂正した。
