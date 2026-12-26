# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom は、社会科学研究の概念、測定規則、推論の前提を明示し、検証できるようにするために設計中のプログラミング言語である。文法は未確定で、インタプリタやコンパイラを含め、言語はまだ実装されていない。

[設計案](docs/design.md#ja)

## 調査における無回答と「該当者なし」という回答

相談相手を尋ねる調査で、AはBとCを挙げた。回答者ごとに挙げた人数を集計するには、次の二つの記録を区別する必要がある。

| 回答者 | 回答 | 相談相手として挙げた人数 |
| --- | --- | --- |
| B | 誰にも相談しなかったと明記 | 0 |
| C | 無回答 | 不明 |

Cが回答していたら誰を挙げたかはわからない。それでも、AがCを挙げたという記録は集計に使える。無回答を0として扱うにはどのような仮定を明示すべきかが、言語設計上の検討課題となる。

この表は特定の言語に依存しない例である。 [他の言語による実装例](https://github.com/MOW-Basoon/wom-research/tree/main/examples/01-advice)

## 関連研究

- [wom-research](https://github.com/MOW-Basoon/wom-research) · 社会科学の文献における主張を複数のプログラミング言語で実装し、比較する。
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · 学術論文間の意味的類似性と引用関係の関連を研究する。

[貢献の手引き](CONTRIBUTING.md#ja) · [利用条件](LICENSING.md#ja) · [引用情報](CITATION.cff) · [作業指針](AGENTS.md)

### [第01版 · 研究記録](RESEARCH.md#ja)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

主セッションがリポジトリの設定、設計案の作成、内部検証を担当した。同じ設定の補助セッション1件が5言語のREADMEの草案を作成した。独立した学術的検討と翻訳の監修はまだ受けていない。
