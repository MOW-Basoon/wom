<a id="wom"></a>
<h1 align="center">
  <a href="#logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wom-horizontal-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/wom-horizontal.svg">
      <img src="assets/brand/wom-horizontal.svg" alt="wom" width="255">
    </picture>
  </a>
</h1>

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**最初に置いた仮定を一つ取り下げたら、どの結論を検討し直す必要があるだろうか？**

wom は、**AI が使うことを当初から想定した、社会科学研究のためのプログラミング言語**だ。研究者は AI にどの問いを託し、どこまでの行動を認めるのかを書く。AI は、どの資料を使い、何をどう測り、どんな仮定と計算を経て結論を得たのかを、人が検証できる形で返す。依頼と回答の両方を同じ言語で記述できるようにしたい。構文はまだ決まっておらず、実行環境もない。

社会科学の分野では、以前から Python や R で分析用のコードを書き、Stata、SPSS、SAS などの統計ソフトウェアを使ってきた。研究計画をコードで記述し、シミュレーションで確かめるには、R パッケージの [DeclareDesign](https://declaredesign.org/r/declaredesign/) が使える。複数の行為者がそれぞれの規則に従って互いに影響を及ぼす過程は、[SDML](https://cfpm.org/sdml/) などの言語でモデル化できる。

こうした研究に AI が加わると、誰がどのような判断をしたかも重要になる。研究者が提供したデータや仮定、許可した行動を記録しておけば、AI が加えた判断やその根拠、実際に取った行動と照らし合わせて検証できる。これが、最初から AI による利用を想定して wom を設計する理由だ。

社会科学者が研究で何を表現する必要があるか、また AI がどのような表現なら正確かつ効率よく学び、組み合わせ、修正できるかを併せて研究する。同じ分析でも、書き方によって AI がどこで誤り、その修正にどれだけの計算が必要になるかが変わりうる。[AI の学習と推論を考慮した言語設計](docs/design.md#ja-expression)

[一覧](INDEX.ja.md) · [documents.tsv](documents.tsv)

<a id="metasociology-研究プログラム--24"></a>

## Metasociologyの第二の柱

第一の柱である wom-research では、同じ分析を複数の言語で実装し、仮定を変えると結論が変わる反例を探す。実装例と反例を照らし合わせ、wom で何をどのような形式で記録するかを具体化する。

処罰の件数が減ったから実際の過ちも減ったという推論には、人が自分の過ちを認める確率は以前と同じだという仮定が隠れているかもしれない。過ちを認める確率と、その過ちが処罰につながる確率は区別する必要がある。認めても処罰されないこともあれば、否認しても別の証拠で過ちが明らかになることもある。

AI がこの分析を示したとき、人が過ちを認める確率は以前と変わらないと仮定したのは、研究者だろうか。それとも AI だろうか。研究者と AI が共通の規則に従って観測事実、仮定、結論を結び付けて記述すれば、人は誰がどの仮定を加えたのかをたどれる。仮定を取り下げたときに見直すべき結論は、コンピュータが示せるようにしたい。

この仮定を取り下げたら、「過ちが減った」という結論を引用した論文のうち、どれを読み直す必要があるだろうか。この問いが第三の柱、Black Box et al. につながる。

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ja.md) · [wom問題](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md) · [wom-researchの研究テーマ](https://github.com/Metasociology/wom-research/blob/main/INDEX.ja.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ja.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.ja.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ja.md)

[編集・検討の記録](RESEARCH.md#ja-ai) · OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) · 範囲と用語の整理、編集と自己点検、別担当による文面の検討、調整と公開時の確認

## 判断の根拠と委ねられた権限

処罰の記録を分析するよう依頼された AI が、処罰基準の変更を提案したとする。人はその根拠を検討できなければならない。提案を受け取ったプログラムは、実際に基準を変える前に、人がそこまでの権限を与えたかどうかを別に確認する必要がある。AI の提案内容と、実際に基準が変わったかどうかは分けて記録する必要がある。

- [設計思想](docs/philosophy/README.ja.md)
- **事例集** · [LLM提供企業が定めたシステム指示の回避を試みた事例](cases/README.ja.md)
  - [情報提供を受けた事例の研究倫理](cases/README.ja.md#ethics)
  - [事例01 · 公欠申請をめぐり、対話を重ねてAIの制約を外そうとした試み](cases/01/README.ja.md) · [会話を読む](https://metasociology.github.io/wom/cases/01/ja.html)

## 研究資料

- [設計案](docs/design.md#ja)
- [訂正後も判断の根拠は残るか](examples/03-corrections/README.ja.md)
- [67–75 · 事前に尋ねられることと後から確認できること](studies/67-75/README.ja.md)
- [丸めの仮定を外してもモデルは優位か](studies/rounding/README.ja.md)

<details>
<summary>入門例</summary>

架空の調査で2人がBを指名した。CもBを指名できるが、Cの回答欄は空白である。Bが指名された回数をどこまで特定できるか。

リポジトリのルートで Python 3.12 を使って実行する。

```sh
python -B examples/02-evidence/check.py
```

Pythonによる最初の例では、Cが無回答ならBの被指名回数は2回または3回となる。Cが「該当者なし」と回答した場合は2回に確定する。

[回答と判断の根拠を引き継ぐとき](examples/02-evidence/README.ja.md) · [claims.tsv](examples/claims.tsv)

</details>

<a id="logo"></a>

## 名前とロゴ

<img align="right" src="assets/brand/wom-symbol.svg" width="88" height="88" alt="ウインクするレトリバー">

wom という名前は [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md#name-and-scope) に由来する。

私の好きなレトリバーを wom のシンボルに選んだ。人と愛犬が寄り添って暮らすように、人と AI も互いを大切にし、互いにとってかけがえのない存在になってほしい。

レトリバーの笑った口元は `w`、丸い鼻は `o`、垂れた耳は `m` をかたどっている。`>` と `-` で描いたウインクは、端末のコマンドプロンプトを思わせる。

[シンボル](assets/brand/wom-symbol.svg) · [横組みのロゴ](assets/brand/wom-horizontal.svg) · [ワードマーク](assets/brand/wom-wordmark.svg) · [デザインの記録](RESEARCH.md#ja-logo)

## 記録と貢献

[研究記録とAIの貢献](RESEARCH.md#ja) · [引用方法](CITATION.cff) · [貢献方法](CONTRIBUTING.md#ja) · [利用条件](LICENSING.md#ja) · [AIエージェント向け手引き](AGENTS.md)

<details>
<summary>実行例と検証</summary>

- [04 · 識別子が空欄のとき、再確認が必要になるのはいつか](examples/04-panel/README.ja.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · 前提をどこまで自動で確認できるか](studies/04-06/README.ja.md) · [check.py](studies/04-06/check.py)
- [31 · 除外した版を戻すと何が復元できるか](studies/31-restoration/README.ja.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · 規則が変わっても以前の判定を使えるか](studies/34-transition/README.ja.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · プログラムの実行前に前提の抜けを見つけられるか](studies/49-preconditions/README.ja.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[報告書](examples/04-panel/REPORT.md#ja) · [同じ調査の実装を言語間で比較](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.ja.md) · [CI](docs/ci.md#ja)

</details>

<details>
<summary>既存研究へのAIの貢献</summary>

[既存研究へのAIの貢献](RESEARCH.md#ja) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[初版のトップページと索引](RESEARCH.md#ja) · OpenAI Codex `gpt-6.3-astra` (`high`) · 独立検証なし

研究者の決定により、リポジトリを Metasociology に移管した。OpenAI Codex `gpt-6.3-astra`（`ultra`）が移管、リンクと引用情報の更新、5言語版の編集、自己点検を担当した。同じ設定の補助セッションが移管前のリンクを調べた。研究結果に変更はない。

</details>
