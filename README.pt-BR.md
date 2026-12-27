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

## Evidências e correções

O que muda ao registrar a falta de resposta separadamente? Qual pressuposto deixa de valer quando chega uma resposta tardia? Dois exemplos em Python examinam os resultados possíveis e as contradições.

[02 · Como preservar as respostas e as evidências](examples/02-evidence/README.pt-BR.md) · [03 · As evidências continuam válidas após uma correção?](examples/03-corrections/README.pt-BR.md) · [Índice de afirmações](examples/claims.tsv) · [Registro de pesquisa](RESEARCH.md#pt-br)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados, o código e as cinco versões e executou os testes. Outro revisor com a mesma configuração é responsável por verificar os exemplos e os links desta versão.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Outro revisor recalculou os principais resultados dos rascunhos anteriores de 02 e 03 e comparou as cinco versões de 03. A integração e os ajustes de redação vieram após essa revisão. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários.

## [04 · Quando um identificador em branco exige nova consulta?](examples/04-panel/README.pt-BR.md)

Após uma correção, quando é preciso conferir novamente o vínculo entre registros ou os dois códigos de “sim”? Uma pesquisa fictícia distingue as verificações para confirmar um aumento das necessárias para quantificá-lo.

[Verificações compartilhadas](examples/04-panel/REPORT.md#pt-br) · [Índice de afirmações](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados e os programas e comparou na íntegra o texto principal e o suplemento nos cinco idiomas. Outro revisor com a mesma configuração é responsável pela reprodução e pela conferência dos documentos da edição integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

No rascunho anterior, esse revisor recalculou a primeira tabela e comparou as definições, essa tabela e sua primeira interpretação nos cinco idiomas. Somente em coreano leu na íntegra as seções restantes e o suplemento. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários. A sintaxe de wom continua em discussão.

## [04–06 · Quais pressupostos um programa consegue verificar?](studies/04-06/README.pt-BR.md)

Quais conclusões precisam ser revistas quando a codificação muda ou chega uma resposta tardia? Com dados sintéticos, comparamos a transferência de pressupostos, a possibilidade de condições sobre indicações ocorrerem juntas e a nova verificação dos códigos.

[check.py](studies/04-06/check.py) · [Registro da pesquisa e alcance da revisão](RESEARCH.md#pt-br)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa definiu as perguntas e o escopo da publicação. O responsável pelo projeto da linguagem elaborou os experimentos, o código, as correções e as cinco versões e fez as verificações internas. Outro responsável com a mesma configuração cuida da coordenação da publicação e das verificações de integração.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

O mesmo revisor examinou o original e a revisão 2 em duas rodadas e recalculou resultados selecionados separadamente. Na primeira, impôs condições a 04 e 06 e recomendou limitar as conclusões de 05. Na segunda, confirmou a resolução das nove observações anteriores, aprovou 05 e 06 e condicionou 04 a melhorias na validação das entradas.

A correção da leitura do texto original na revisão 3, o código público, as explicações, as cinco versões linguísticas e a preparação dos arquivos passaram apenas por verificações internas. Esta edição não teve outra revisão independente nem revisão acadêmica ou linguística por pessoas.

## [31 · O que se recupera ao reincluir uma versão?](studies/31-restoration/README.pt-BR.md)

Apagar o número de uma versão do registro inicial durante uma exclusão temporária pode impedir que se determine se ela atendia aos critérios originais. Neste exemplo, manter o registro inicial separado da exclusão vigente permite saber se resta alguma versão elegível.

## [34 · É possível manter a decisão quando mudam as regras de correção?](studies/34-transition/README.pt-BR.md)

Inverter a ordem permitida das correções pode gerar duas respostas para o mesmo registro. O estudo 34 compara quais registros podem ser transferidos para uma nova regra antes e logo depois da primeira correção.

## [49 · É possível detectar uma premissa omitida antes de executar o programa?](studies/49-preconditions/README.pt-BR.md)

Saber se falta uma verificação depende do plano de pesquisa. No estudo 49, um verificador em Python e uma proposta de regras para wom expressa em SQLite detectaram as mesmas omissões. Alguns programas ficaram fora do alcance de ambos.

## [67–75 · O que perguntar de antemão e o que conferir depois](studies/67-75/README.pt-BR.md)

É possível reutilizar uma conclusão após uma correção? Seus fundamentos podem mudar mesmo quando o resultado permanece igual. Além disso, cada par de respostas pode ser compatível sem que as três o sejam ao mesmo tempo. Examinamos essas questões com regras de comunicação e pesquisas de indicação simuladas.

## Pesquisas relacionadas

- [wom-research](https://github.com/MOW-Basoon/wom-research) · Compara implementações de afirmações da literatura em ciências sociais em diferentes linguagens de programação.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · Investiga a relação entre a similaridade semântica e os vínculos de citação entre artigos científicos.

[Como contribuir](CONTRIBUTING.md#pt-br) · [Licenças](LICENSING.md#pt-br) · [Como citar](CITATION.cff) · [Diretrizes de trabalho](AGENTS.md)

### [Edição 01 · Registro da pesquisa](RESEARCH.md#pt-br)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A sessão principal configurou o repositório, redigiu a proposta de projeto e realizou as verificações internas. Uma sessão auxiliar com a mesma configuração preparou os rascunhos do README em cinco idiomas. A revisão acadêmica independente e a revisão das traduções estão pendentes.
