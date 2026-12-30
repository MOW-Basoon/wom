# 49 · É possível detectar uma premissa omitida antes de executar o programa?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Saber se falta uma verificação depende do plano de pesquisa. No estudo 49, um verificador em Python e uma proposta de regras para wom expressa em SQLite detectaram as mesmas omissões. Alguns programas ficaram fora do alcance de ambos.

## Condições da comparação

Antes de analisar uma versão simulada, é preciso verificar os dados compartilhados (`origin=shared`), a edição (`edition=v1`), a regra de análise (`policy=A` ou `B`, conforme o plano) e o indicador de aprovação (`approval=yes`). Em cada caminho que retorna um resultado, os campos e valores verificados devem corresponder exatamente ao plano, assim como a regra a ser chamada. Admitem-se verificações idênticas repetidas. O indicador não comprova a aprovação real.

## 49.1 · Uma linha omitida

Este é o exemplo `A-drop_approval`. A função `need` compara um campo com um valor e `issue` solicita o cálculo segundo a regra indicada. O código compila, mas omite a verificação da aprovação. Ambos os verificadores o rejeitam. Em outro plano exploratório que dispensa o indicador, ambos aceitam o mesmo código. Essa decisão não concede autorização real para executá-lo.

```python
def report(row):
    need(row, 'origin', 'shared')
    need(row, 'edition', 'v1')
    need(row, 'policy', 'A')
    return issue(row, 'A')
```

## 49.2 · O que os verificadores conseguiram interpretar

Dos 44 programas iniciais, 32 tinham defeitos e 12 eram válidos. Os dois planos incluíram mudanças de ordem, repetições, ramificações, verificações omitidas, valores trocados, retornos antecipados e chamadas à regra errada, entre outros casos. `compile` indica a compilação normal do Python, que não verifica o plano. Um analisador comum extrai da mesma árvore sintática do Python os caminhos para a condição falsa e verdadeira. O Python compara conjuntos e o SQLite verifica as diferenças nos dois sentidos. Como os resultados coincidiram, cada uma das três etapas seguintes ocupa uma linha.

`basic` reconhece chamadas individuais. `expanded` inclui as chamadas agrupadas. `unrolled` também admite um laço simples sobre uma sequência constante. Casos fora do escopo não recebem permissão de execução nem contam como defeitos detectados.

| Etapa | Com defeito, rejeitados | Com defeito, aceitos | Com defeito, fora do escopo | Válidos aceitos | Válidos rejeitados | Válidos fora do escopo |
|---|---:|---:|---:|---:|---:|---:|
| compile | 0 | 32 | 0 | 12 | 0 | 0 |
| basic | 30 | 0 | 2 | 8 | 0 | 4 |
| expanded | 30 | 0 | 2 | 10 | 0 | 2 |
| unrolled | 32 | 0 | 0 | 12 | 0 | 0 |

## 49.3 · Contraexemplos adicionais

Depois de ampliar o analisador com base nos exemplos iniciais, acrescentamos 4 programas com `break`. Nos 2 válidos, a condição de parada nunca é satisfeita. Nos 2 com defeito, o laço para logo antes de verificar a aprovação. Ambos os verificadores classificaram os quatro programas como fora do escopo.

## Limites

Comparamos apenas verificações anteriores à execução em programas simulados de autoria própria. É preciso distinguir o efeito de acrescentar uma verificação à compilação do Python do efeito da notação. Os dois verificadores podem deixar passar um caminho omitido pelo analisador comum. O exemplo não avalia código Python arbitrário, resultados em tempo de execução, comportamento dos usuários nem a necessidade de uma linguagem independente. Não se implementou uma linguagem independente. Respostas certas dizem respeito ao que vale em todas as formas possíveis de completar dados incompletos. Aqui se verificam requisitos em caminhos predefinidos. Não se pressupõe uma garantia geral para SQL com base no artigo citado nem se aplica um teorema de minimização de estados.

## Reprodução

Execute na raiz do repositório com Python 3.12. O código gerado é compilado e analisado sem executar as funções de exemplo. Antes de exibir o resultado, check.py compara toda a saída calculada com results.json. São aceitas as quebras de linha LF e CRLF. Se houver qualquer outra diferença, o programa termina com o código 1 sem exibir o resultado. `cases` contém os exemplos iniciais e `transfer` os adicionais. Os pares de decisões seguem a ordem Python, SQLite. Em `aggregate`, `native` indica a compilação e as contagens seguem a ordem aceitar, rejeitar, fora do escopo. Os caminhos em claims.json indicam os resultados de cada seção.

```sh
python -X utf8 -B studies/49-preconditions/check.py
```

[check.py](check.py) · [rules.sql](rules.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Verificação de premissas de pesquisa antes da execução. Estudo 49, revisão 1. Materiais simulados e código de autoria própria. Cite o commit utilizado. A seguir consta uma referência sobre respostas certas.

Leonid Libkin (2015). [SQL’s Three-Valued Logic and Certain Answers](https://doi.org/10.4230/LIPIcs.ICDT.2015.94). ICDT, LIPIcs 31, 94–109, p. 95 (3).

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo desenho do estudo criou os exemplos, implementou as verificações, traduziu os textos e realizou a conferência interna. Outro revisor com as mesmas configurações conferiu os programas e as decisões do estudo. O exemplo para publicação e as traduções integrais são verificados separadamente. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor leu os programas do estudo e conferiu as decisões com um analisador próprio. A versão para publicação e as traduções integrais foram preparadas depois. Essa revisão não autorizou a publicação.

[Início](../../README.pt-BR.md) · [RESEARCH](../../RESEARCH.md#pt-br) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#pt-br)
