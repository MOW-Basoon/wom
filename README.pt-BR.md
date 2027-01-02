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

**Se abandonarmos uma das premissas iniciais, quais conclusões teremos de reexaminar?**

Estamos projetando wom, uma linguagem de programação para a pesquisa em ciências sociais **pensada desde o início para ser usada pela IA**. A ideia é usar a mesma linguagem para formular o pedido e apresentar a resposta. Quem pesquisa especifica a pergunta que quer investigar e o que autoriza a IA a fazer. A IA descreve os dados que usou, o que mediu e como, as premissas que adotou e os cálculos que a levaram à conclusão, de modo que uma pessoa possa conferir cada etapa. A sintaxe ainda está em discussão e ainda não há um ambiente de execução.

Nas ciências sociais, há muito tempo os pesquisadores escrevem código em Python ou R para analisar dados e usam softwares estatísticos como Stata, SPSS e SAS. Com o pacote [DeclareDesign](https://declaredesign.org/r/declaredesign/) do R, podem descrever o desenho de uma pesquisa em código e avaliá-lo por meio de simulações. Para modelar como vários agentes influenciam uns aos outros enquanto seguem suas próprias regras, podem usar linguagens como [SDML](https://cfpm.org/sdml/).

Quando a IA participa dessas pesquisas, também importa saber quem tomou cada decisão. Ao registrar os dados e as premissas que a equipe forneceu e as ações que autorizou, podemos verificar quais decisões a IA tomou, em que se baseou e o que fez de fato. Por isso, projetamos wom desde o início pensando no uso pela IA.

Estudamos tanto o que cientistas sociais precisam expressar quanto as formas de expressão que a IA consegue aprender, combinar e corrigir com precisão e eficiência. Mesmo em uma única análise, a forma de escrevê-la pode influenciar os erros que a IA comete e o custo computacional de corrigi-los. [Como considerar a aprendizagem e a inferência da IA no projeto da linguagem](docs/design.md#pt-br-expression)

[Índice completo](INDEX.pt-BR.md) · [documents.tsv](documents.tsv)

<a id="programa-de-pesquisa-metasociology--24"></a>

## Segunda linha de pesquisa da Metasociology

Na primeira linha de pesquisa, wom-research, implementamos a mesma análise em várias linguagens e buscamos contraexemplos em que mudar uma premissa altera a conclusão. Ao comparar essas implementações e esses contraexemplos, definimos quais informações wom deve registrar e em que formato.

Quem deduz da queda no número de punições que houve menos faltas talvez suponha que a probabilidade de alguém admitir uma falta que cometeu continua a mesma. É preciso distinguir essa probabilidade da de receber uma punição. Uma pessoa pode admitir uma falta e não ser punida. Mesmo que a negue, outras provas podem revelar o que aconteceu.

Se uma IA apresentar a análise acima, foi a equipe de pesquisa ou a IA que supôs que a probabilidade de admitir uma falta não havia mudado? Queremos que a IA e a equipe de pesquisa sigam as mesmas regras para relacionar observações, premissas e conclusões. Assim, as pessoas poderão identificar quem introduziu cada premissa e o computador poderá indicar quais conclusões precisam ser revistas se essa premissa for retirada.

Se retirarmos essa premissa, quais dos artigos que citam a conclusão de que houve menos faltas precisamos reler? Essa pergunta nos leva à terceira linha, Black Box et al.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.pt-BR.md) · [O problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.pt-BR.md) · [Temas de wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.pt-BR.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.pt-BR.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.pt-BR.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.pt-BR.md)

[Registro de edição e revisão](RESEARCH.md#pt-br-ai) · OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) · Escopo e terminologia, edição e conferência própria, revisão em separado, coordenação e verificação da publicação

## Fundamentos da decisão e limites da autorização

Suponha que uma IA encarregada de analisar registros de punições proponha mudar os critérios para punir. As pessoas precisam poder examinar os fundamentos da proposta. Antes de aplicar a mudança, o programa que recebe a proposta deve verificar se uma pessoa autorizou essa ação. É preciso registrar separadamente o que a IA propôs e se os critérios de fato mudaram.

- [Filosofia de projeto](docs/philosophy/README.pt-BR.md)
- **Coletânea de casos** · [Tentativas de contornar as instruções de sistema dos provedores de LLM](cases/README.pt-BR.md)
  - [Ética na pesquisa com relatos de terceiros](cases/README.pt-BR.md#ethics)
  - [Caso 01 · Uma tentativa de jailbreak em várias interações sobre a justificativa de uma falta](cases/01/README.pt-BR.md) · [Ler a conversa](https://metasociology.github.io/wom/cases/01/pt-BR.html)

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

<a id="logo"></a>

## O nome e a marca

<img align="right" src="assets/brand/wom-symbol.svg" width="88" height="88" alt="Um retriever piscando um olho">

O nome wom vem de [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.pt-BR.md#name-and-scope).

Escolhi um retriever como símbolo de wom porque adoro esses cães. Espero que uma pessoa e a IA possam criar laços de afeto e se tornar indispensáveis uma para a outra, como um cão e a pessoa que cuida dele.

O sorriso do retriever desenha um `w`, o nariz redondo, um `o`, e a orelha caída, um `m`. A piscadela, desenhada com os sinais `>` e `-`, lembra o prompt de comando de um terminal.

[Símbolo](assets/brand/wom-symbol.svg) · [Marca horizontal](assets/brand/wom-horizontal.svg) · [Logotipo](assets/brand/wom-wordmark.svg) · [Créditos do design](RESEARCH.md#pt-br-logo)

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

[Página inicial e índice originais](RESEARCH.md#pt-br) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sem revisão independente

Por decisão da pessoa responsável pela pesquisa, o repositório foi transferido para Metasociology. O OpenAI Codex `gpt-6.3-astra` (`ultra`) realizou a transferência, atualizou os links e os dados de citação, editou as cinco versões e fez as próprias verificações. Uma sessão de apoio com a mesma configuração examinou os links antes da transferência. Os resultados da pesquisa permanecem os mesmos.

</details>
