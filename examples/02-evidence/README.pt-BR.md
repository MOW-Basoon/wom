# Como preservar as respostas e as evidências

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Três pesquisas fictícias mostram quais informações outra pessoa precisa receber para reproduzir a análise. São exemplos de projeto em revisão. Na raiz do repositório, execute o comando abaixo com o Python 3.12 e a biblioteca padrão.

```sh
python -B examples/02-evidence/check.py
```

```text
1  no_reply={2,3}  explicit_none={2}
2  total=54  B_alone=3  BC_mutual=1  both=0
3  increased=yes  change_pp={+20,+40}  exact_needs=B
```

1. Duas pessoas já indicaram B. Neste CSV, tanto a falta de resposta de C quanto a declaração explícita de que C não indicou ninguém deixam a mesma célula em branco. Um indicador de resposta distingue os casos. B pode receber 2 ou 3 indicações no primeiro caso e exatamente 2 no segundo.

2. Cada uma de quatro pessoas pode indicar no máximo uma outra pessoa. Sabe-se apenas que houve duas indicações no total. Das 54 configurações possíveis, B ocupa o primeiro lugar sem empate em 3, e B e C se indicam mutuamente em 1. As duas condições ocorrem juntas em 0 casos. A indicação recíproca gera empate.

3. Antes, uma das cinco pessoas respondeu “sim”. As respostas posteriores são (0, 1) no formulário A e (0, 0, 1) no B. A proporção aumentou independentemente de o “sim” ter sido codificado como 0 ou 1 em cada formulário. A variação é de +20 ou +40 pontos percentuais. Basta conferir a codificação de B para determinar o valor.

Cada linha se refere a uma pesquisa diferente. No terceiro exemplo, A e B são formulários. As contagens de possibilidades não indicam probabilidades. Os exemplos não demonstram a necessidade de uma linguagem independente nem economia de tempo na prática.

[Código](check.py) · [Proposta de projeto](../../docs/design.md#pt-br) · [Registro de pesquisa](../../RESEARCH.md#pt-br) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#pt-br)

Os dados e o código foram criados para estes exemplos. Ao citar, indique o número do exemplo e o commit utilizado. [wom contributors (2026)](../../CITATION.cff) · [Índice de afirmações](../claims.tsv)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados, o código e as cinco versões e executou os testes. Outro revisor com a mesma configuração é responsável por verificar os exemplos e os links desta versão.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Outro revisor recalculou os principais resultados dos rascunhos anteriores de 02 e 03 e comparou as cinco versões de 03. A integração e os ajustes de redação vieram após essa revisão. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários.
