# wom

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**最初に置いた仮定を一つ取り下げたら、どの結論を検討し直す必要があるだろうか？**

wom は、社会科学の研究に使うために設計を進めているプログラミング言語だ。何をどのように測り、どの仮定からどの結論を導いたのかをコードに残せるようにしたい。仮定が変わったときに、検討し直すべき結論をコンピューターが示せるようにするのが目標だ。文法はまだ決まっておらず、実行環境もない。

[一覧](INDEX.ja.md) · [documents.tsv](documents.tsv)

<a id="metasociology-研究プログラム--24"></a>

## Metasociologyの第二の柱

第一の柱である wom-research で見つけた仮定と結論の関係を、wom の設計に生かす。処罰の件数が減ったから実際の過ちも減ったという推論には、人が自分の過ちを認める確率は以前と同じだという仮定が隠れているかもしれない。

既存の言語でも処罰の件数を集計し、仮定をコードに残すことはできる。ただし、仮定の書き方が研究者ごとに違えば、推論を検証する人はまず、その研究での書き方を読み解く必要がある。そこで、どの観察と仮定からどの結論を導いたかを誰もが共通の方法で記述し、確かめられるように、社会科学の研究に特化した言語を設計している。

人が過ちを認める確率は変わらないという仮定を取り下げたら、「過ちが減った」という結論を引用した論文のうち、どれを読み直す必要があるだろうか。この問いが第三の柱、Black Box et al. につながる。

wom という名前は [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md#name-and-scope) に由来する。

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ja.md) · [wom問題](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md) · [wom-researchの研究テーマ](https://github.com/Metasociology/wom-research/blob/main/INDEX.ja.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ja.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.ja.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ja.md)

[編集・検討の記録](RESEARCH.md#ja-research-design)

## 判断の根拠と委ねられた権限

AIに研究を任せるときにも、同じように根拠を確かめる必要がある。AIが出した結論を検討するには、どのような資料と仮定に基づいているのかを知る必要がある。AIがその結論に沿って行動しようとするときは、誰がどこまで任せたのかも別に確かめる必要がある。

- [設計思想](docs/philosophy/README.ja.md)
- **事例集** · [LLM提供者が定めたシステム指示の回避を試みた事例](cases/README.ja.md)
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
