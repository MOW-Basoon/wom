# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom é uma linguagem de programação em fase de concepção para expressar regras de mensuração e pressupostos de inferência nas ciências sociais. A sintaxe está em discussão e ainda não há um ambiente de execução.

[Índice completo](INDEX.pt-BR.md) · [documents.tsv](documents.tsv)

## Programa de pesquisa Metasociology · 2/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.pt-BR.md) · Implementar em várias linguagens as regras de mensuração de artigos de ciências sociais e identificar quando os mesmos dados geram resultados diferentes.
2. **wom** · Projetar uma linguagem que registre os pressupostos da mensuração e da inferência junto com as conclusões e seus fundamentos para permitir a revisão do raciocínio.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.pt-BR.md) · Comparar as relações de citação entre artigos com sua semelhança semântica e examinar quais interpretações o contexto de uma citação sustenta.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.pt-BR.md) · Investigar como interagem as condições psicológicas e sociais que influenciam a maneira de falar e escrever.

[Relações entre os estudos e alcance da revisão editorial](RESEARCH.md#pt-br)

## Estudos

- [Proposta de design](docs/design.md#pt-br)
- [As evidências continuam válidas após uma correção?](examples/03-corrections/README.pt-BR.md)
- [67–75 · O que perguntar de antemão e o que conferir depois](studies/67-75/README.pt-BR.md)
- [O modelo mantém a vantagem sem a hipótese de arredondamento?](studies/rounding/README.pt-BR.md)

<details>
<summary>Exemplo introdutório</summary>

Em uma pesquisa simulada, duas pessoas indicaram B. C também poderia indicar B, mas o campo de resposta de C está em branco. Quantas indicações B recebeu?

Execute o exemplo na raiz do repositório com Python 3.12.

```sh
python -B examples/02-evidence/check.py
```

No primeiro exemplo em Python, se C não respondeu, B pode ter recebido duas ou três indicações. Se C declarou que não indicou ninguém, B recebeu duas.

[Como preservar as respostas e as evidências](examples/02-evidence/README.pt-BR.md) · [claims.tsv](examples/claims.tsv)

</details>

## Créditos e contribuições

[Registro da pesquisa e contribuições da IA](RESEARCH.md#pt-br) · [Como citar](CITATION.cff) · [Como contribuir](CONTRIBUTING.md#pt-br) · [Licenças](LICENSING.md#pt-br) · [Instruções para agentes](AGENTS.md)

<details>
<summary>Exemplos e verificações</summary>

- [04 · Quando um identificador em branco exige nova consulta?](examples/04-panel/README.pt-BR.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · Quais pressupostos um programa consegue verificar?](studies/04-06/README.pt-BR.md) · [check.py](studies/04-06/check.py)
- [31 · O que se recupera ao reincluir uma versão?](studies/31-restoration/README.pt-BR.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · É possível manter a decisão quando mudam as regras de correção?](studies/34-transition/README.pt-BR.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · É possível detectar uma premissa omitida antes de executar o programa?](studies/49-preconditions/README.pt-BR.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[Relatório](examples/04-panel/REPORT.md#pt-br) · [Comparar implementações da mesma pesquisa](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.pt-BR.md) · [CI](docs/ci.md#pt-br)

</details>

<details>
<summary>Contribuições da IA aos estudos anteriores</summary>

[Contribuições da IA aos estudos anteriores](RESEARCH.md#pt-br) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[Página inicial e índice](RESEARCH.md#pt-br) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sem revisão independente

Por decisão da pessoa responsável pela pesquisa, o repositório foi transferido para Metasociology. O OpenAI Codex `gpt-6.3-astra` (`ultra`) realizou a transferência, atualizou os links e os dados de citação, editou as cinco versões e fez as próprias verificações. Uma sessão de apoio com a mesma configuração examinou os links antes da transferência. Os resultados da pesquisa permanecem os mesmos.

</details>
