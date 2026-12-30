# As evidências continuam válidas após uma correção?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Uma pesquisa fictícia de indicações permite examinar quando um pressuposto deixa de valer após a chegada de uma resposta tardia e quais evidências sustentam a conclusão anterior.

Cada participante (A, B, C e D) pode indicar no máximo uma outra pessoa. Execute o comando na raiz do repositório com a biblioteca padrão do Python 3.12.

```sh
python -B examples/03-corrections/check.py
```

```text
two = yes open no conflict
C = -:2 A:2 B:3 D:2
tie = BAAB A=2 B=2
total = 0:no 1:no 2:open
```

1. A e D indicam B. B não indica ninguém. C ainda não respondeu. B recebeu exatamente duas indicações? Se o pressuposto de que C não indicou ninguém valer apenas enquanto faltar a resposta, a afirmação fica confirmada (yes). Ao retirar o pressuposto, a questão fica em aberto (open). Se C responder que indicou B, o pressuposto temporário deixa de valer e a afirmação é refutada (no). Se outro registro continuar a afirmar que C não indicou ninguém, há uma contradição (conflict).

2. Há quatro respostas possíveis de C. Se C não indicar ninguém (-) ou indicar A ou D, B recebe duas indicações. Se C indicar B, B recebe três. É preciso saber a resposta de C para determinar o número exato, mas B já ocupa a primeira posição sem empate.

3. Em outro caso, BAAB mostra quem recebeu a indicação de A, B, C e D, nessa ordem. A e B recebem duas indicações cada. “Exatamente duas” e “exatamente duas e a primeira posição sem empate” são perguntas diferentes.

4. Agora só se conhece o total de indicações. Mesmo após a correção de 0 para 1, ainda se pode descartar que B tenha recebido duas indicações, embora tenha mudado o total que sustenta essa conclusão. Se o total for 2, B pode ou não ter recebido ambas.

O alcance do pressuposto é informado de início. O exemplo não permite inferi-lo apenas pelos dados nem demonstra a necessidade de uma linguagem de programação independente. A sintaxe de wom segue em discussão.

[Código](check.py) · [Proposta de projeto](../../docs/design.md#pt-br) · [Registro de pesquisa](../../RESEARCH.md#pt-br) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#pt-br)

Os dados e o código foram criados para estes exemplos. Ao citar, indique o número do exemplo e o commit utilizado. [wom contributors (2026)](../../CITATION.cff) · [Índice de afirmações](../claims.tsv)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados, o código e as cinco versões e executou os testes. Outro revisor com a mesma configuração é responsável por verificar os exemplos e os links desta versão.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Outro revisor recalculou os principais resultados dos rascunhos anteriores de 02 e 03 e comparou as cinco versões de 03. A integração e os ajustes de redação vieram após essa revisão. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários.
