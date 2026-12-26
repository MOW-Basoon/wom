# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom é uma linguagem de programação em fase de concepção que visa explicitar e verificar conceitos, regras de mensuração e pressupostos das inferências na pesquisa em ciências sociais. A sintaxe ainda está em discussão. Ainda não há implementação da linguagem, intérprete ou compilador.

[Proposta de projeto da linguagem](docs/design.md#pt-br)

## Ausência de resposta e declaração explícita de que ninguém foi indicado

Em uma pesquisa que pergunta a quem se pediu conselho, A indica B e C. Para contar quantas pessoas cada participante indicou, é preciso distinguir dois registros.

| Participante | Resposta | Número de pessoas indicadas |
| --- | --- | --- |
| B | Declara que não pediu conselho a ninguém | 0 |
| C | Sem resposta | Desconhecido |

Não sabemos quem C teria indicado. Ainda assim, podemos contabilizar a indicação de C por A. Uma questão para o projeto da linguagem é qual pressuposto se deve explicitar para atribuir o valor 0 a uma resposta ausente.

A tabela ilustra o problema sem recorrer à sintaxe de uma linguagem específica. [Implementações em outras linguagens](https://github.com/MOW-Basoon/wom-research/tree/main/examples/01-advice)

## Pesquisas relacionadas

- [wom-research](https://github.com/MOW-Basoon/wom-research) · Compara implementações de afirmações da literatura em ciências sociais em diferentes linguagens de programação.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · Investiga a relação entre a similaridade semântica e os vínculos de citação entre artigos científicos.

[Como contribuir](CONTRIBUTING.md#pt-br) · [Licenças](LICENSING.md#pt-br) · [Como citar](CITATION.cff) · [Diretrizes de trabalho](AGENTS.md)

### [Edição 01 · Registro da pesquisa](RESEARCH.md#pt-br)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A sessão principal configurou o repositório, redigiu a proposta de projeto e realizou as verificações internas. Uma sessão auxiliar com a mesma configuração preparou os rascunhos do README em cinco idiomas. A revisão acadêmica independente e a revisão das traduções estão pendentes.
