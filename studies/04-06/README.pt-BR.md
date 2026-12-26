# 04–06 · Quais pressupostos um programa consegue verificar?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**As ferramentas existentes permitiram implementar as verificações dos três experimentos.** Quando se informa se 0 ou 1 significa “sim”, um programa pode determinar quais conclusões rever após uma mudança de código. Sem registro da mudança, as mesmas observações podem levar a respostas diferentes. Nestes casos, não encontramos um problema que exigisse uma linguagem independente.

## Como reproduzir

Execute na raiz do repositório. Testado com Python 3.12.10, SQLite 3.49.1 e Node.js 24.14.0. Dispensa pacotes adicionais e dados externos. A última linha do [programa](check.py) é `04-06 OK`.

```sh
python -B studies/04-06/check.py
```

Os números resultam da enumeração exaustiva de casos sintéticos próprios. Não medimos a frequência de erros nem o tempo de trabalho de pesquisadores. Os pressupostos foram definidos no desenho experimental. A sintaxe e a implementação de wom continuam em aberto.

## 04 · O que se perde na transferência de uma pesquisa?

[handoff.py](handoff.py) · [receiver.mjs](receiver.mjs) · [receiver.sql](receiver.sql)

Distinguimos quatro resultados na mesma pesquisa. Consideramos a mudança entre as pessoas que responderam nas duas ondas, a diferença entre as proporções de “sim” entre os respondentes de cada onda, o intervalo de mudanças possíveis para a lista completa e o resultado de imputar zero às respostas ausentes depois de codificar “sim” como 1 e “não” como 0. Essa imputação supõe que uma resposta ausente não conta como “sim”, independentemente do sentido do código original 0. Sempre subtraímos o valor anterior do posterior.

Duas listas × 8 combinações de códigos × 4 perguntas geraram 64 registros de referência. Para cada registro criamos 5 variantes válidas, 11 omissões de um campo, 11 alterações de um valor e 1 troca pelas condições de outra pergunta. Os nomes comuns e os específicos de cada ferramenta têm correspondência um a um, portanto espera-se concordância com regras idênticas. Os dois receptores receberam os mesmos 1.792 pares de textos originais para cada conjunto de nomes (comum, JavaScript e SQL). Os números da tabela são por receptor e conjunto de nomes.

| Verificação | Válidos aceitos | Erros barrados | Erros aceitos | Válidos barrados |
| --- | ---: | ---: | ---: | ---: |
| Presença | 320 | 704 | 768 | 0 |
| Significado | 320 | 1472 | 0 | 0 |
| Correspondência literal | 128 | 1472 | 0 | 192 |

A verificação de significado considera `30d` e `P30D` equivalentes por definição prévia e permite alterar ou omitir o rótulo de exibição. Ao copiar o valor incorreto também para a referência, os 704 erros passaram.

**Primeiro verificam-se os nomes no texto original.** O trecho `"window":"90d","window":"30d"` é rejeitado nas duas ordens. Antes, o último valor substituía o primeiro e os receptores divergiam diante de nomes não registrados. Agora o JavaScript decodifica cada nome e o SQLite conta as linhas de `json_each`. Ambos exigem objetos JSON sem aninhamento e com valores de texto, tanto na referência quanto na entrada. Os testes abrangem `\u0077indow` e `window`, além de `lookback` e `period` nos respectivos conjuntos de nomes. Todos os 18.432 casos de duplicação e os 1.152 de chaves não registradas por conjunto foram rejeitados. Até uma observação inofensiva apenas na referência ou nos dois lados é barrada. Três zeros podem vir acompanhados de motivos diferentes, como `unknown-key`, `missing-field` ou `duplicate-key`.

**Entrada repetida.** Nas duas representações, as quantidades de valores mantidos e de locais para corrigir um código comum foram 88/8 com cópias por resultado, 40/2 com uma fonte por ferramenta e 20/1 com uma fonte compartilhada. Cada uma das duas ferramentas recebe 8 campos comuns e 3 específicos para cada uma das quatro perguntas. O experimento inicial gerou as quatro condições extremas e as duas intermediárias foram calculadas à parte. Aqui executamos as seis. Em todas, 88 valores chegam às ferramentas e 8 mudam.

### Efeitos de uma correção

[corrections.py](corrections.py)

Para duas pessoas, alteramos uma resposta, a inclusão, o formulário, o código, a imputação ou o rótulo por vez. Fixamos o código inicial de “sim” da primeira onda em 1 e depois em 0. Em cada série de 176.256 comparações, a evidência mudou 65.680 vezes, o resultado numérico ou o estado 52.984 vezes e o veredito 34.024 vezes. Acompanhar apenas as linhas que contribuíram para o cálculo anterior deixou passar 6.552 mudanças de veredito. Uma resposta tardia pode incluir outra pessoa na análise.

Nas mesmas 16 sequências de entrega sem a última correção, um índice de versões desatualizado produziu 35 respostas, 24 com evidência incorreta e 8 com veredito incorreto. Exigir as versões do índice atualizado produziu apenas 11 respostas e nenhum dos dois erros. O índice precisa ser exato e completo. Ao trocar códigos opostos, o total de “sim” permaneceu igual em 0/24, 8/32, 6/18 e 6/30 casos para grupos de tamanho (2,3), (3,3), (2,2) e (2,4), respectivamente.

## 05 · Duas possibilidades podem ocorrer juntas?

[nominations.py](nominations.py)

Ninguém pode indicar a si mesmo. `-` significa que a pessoa declarou não ter indicado ninguém e `?` representa não resposta. Distinguimos total livre, total exato fixado e imputação de nenhuma indicação para quem não respondeu. Se a afirmação for verdadeira em todas as redes viáveis, é confirmada. Se for falsa em todas, é refutada. Se houver ambos os resultados, fica em aberto. Sem redes viáveis, há conflito entre os pressupostos.

X significa que B recebe exatamente duas indicações, Y que B fica em primeiro lugar sem empate e Z que B e C se indicam mutuamente. Se nenhuma das quatro pessoas responde, com no máximo uma indicação por pessoa e duas no total, há 54 redes viáveis. Y ocorre em 3 e Z em 1, mas as duas juntas em 0. A reciprocidade usa as duas indicações e leva a um empate. As últimas duas colunas contam os erros de inferir a possibilidade conjunta a partir das possibilidades separadas.

| Pessoas | Limite | Entradas | Viáveis | X e Y | Y e Z |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 4375 | 2375 | 0 | 32 |
| 4 | 2 | 45056 | 16384 | 643 | 161 |
| 5 | 1 | 62208 | 29808 | 168 | 274 |

Na ordem de A a E, `?A??A` e `?-??-` geram os mesmos três vereditos sem um total fixado. No primeiro registro, A já tem duas indicações e B não pode liderar sozinho com duas. No segundo, pode. Manter apenas os três vereditos, a identidade de quem não respondeu e a condição adicional deixa 2.100, 633 e 24.281 entradas indistinguíveis para X com Y, Y com Z e a reciprocidade entre A e D, respectivamente. Ao acrescentar os intervalos individuais de contagem, restam 0, 0 e 6.622. As 2.100 incluem todas as entradas dos grupos com resumo idêntico e respostas diferentes. Os 168 casos acima são erros de inferência.

Aumentar o limite de 1 para 2 nos mesmos registros de quatro pessoas preservou os seis vereditos nas 2.375 entradas viáveis. Outras 200 tornaram-se viáveis e 1.800 continuaram em conflito. Nas 40.050 mudanças viáveis antes e depois, Y e as duas conjunções que incluem Y foram verificadas novamente em todos os casos. Não há evidência de economia nessas três perguntas.

## 06 · Qual código verificar primeiro?

[questions.py](questions.py)

Observamos quantas de 5 pessoas disseram “sim” na primeira onda e quantas escolheram 1 nos formulários posteriores A (2 pessoas) e B (3). A pergunta 0 trata do aumento da proporção de “sim”, a 1 pergunta se essa proporção agora supera a metade, a 2 se a proporção posterior de A supera a de B e a 3 qual foi a mudança exata de proporção. Como o denominador é fixo em 5, o quarto valor de `answers()` guarda o numerador, a diferença inteira entre as contagens de “sim”. Dividindo esse valor por 5, obtemos a diferença de proporções. Com as três contagens observadas iguais a zero e os códigos de “sim” (0,1), só as duas pessoas de A dizem “sim”. Com (1,1), ninguém diz “sim”. As respostas 0 e 2 se invertem.

As combinações de códigos têm o mesmo peso. Paramos de perguntar quando resta uma única combinação de respostas. São 72 trios de contagens × 9 estados de conhecimento dos códigos × 15 conjuntos de perguntas, totalizando 9.720 estados. **O custo mínimo é igual por definição, pois a prioridade só desempata escolhas de mesmo custo.** A primeira verificação mudou em 444 estados. A ordem das perguntas influenciou 4 conjuntos com prioridade para A e 3 com prioridade para B. A tabela compara o planejamento conjunto com os intervalos entre diferentes ordens de processamento sequencial. A unidade é o total de verificações individuais de códigos em 288 casos iniciados com os dois códigos desconhecidos.

| Perguntas | Plano conjunto | A primeiro | B primeiro |
| --- | ---: | ---: | ---: |
| 0 + 1 | 336 | 336–368 | 336–352 |
| 0 + 2 | 352 | 368–376 | 368–384 |
| 1 + 2 | 336 | 336–384 | 336–336 |
| 0 + 1 + 2 | 368 | 368–400 | 368–384 |

Com o mesmo procedimento, CSV e JSON deram respostas e sequências de verificação idênticas. Processar as quatro perguntas duas vezes exigiu 2.624 verificações ao começar do zero a cada pergunta, 960 ao reutilizar informações apenas dentro de cada ferramenta e 480 ao transferir informações do mesmo formulário e versão. Quando a inversão do código de A foi sinalizada por uma nova versão, a reutilização por versão produziu 0 erros. Sem esse sinal, 496 das 1.152 respostas após a transferência estavam erradas. As duas representações precisam de evidência da mudança.

## Projeto e revisão

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa definiu as perguntas e o escopo da publicação. O responsável pelo projeto da linguagem elaborou os experimentos, o código, as correções e as cinco versões e fez as verificações internas. Outro responsável com a mesma configuração cuida da coordenação da publicação e das verificações de integração.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

O mesmo revisor examinou o original e a revisão 2 em duas rodadas e recalculou resultados selecionados separadamente. Na primeira, impôs condições a 04 e 06 e recomendou limitar as conclusões de 05. Na segunda, confirmou a resolução das nove observações anteriores, aprovou 05 e 06 e condicionou 04 a melhorias na validação das entradas.

A correção da leitura do texto original na revisão 3, o código público, as explicações, as cinco versões linguísticas e a preparação dos arquivos passaram apenas por verificações internas. Esta edição não teve outra revisão independente nem revisão acadêmica ou linguística por pessoas.

[← wom](../../README.pt-BR.md) · [Registro da pesquisa e alcance da revisão](../../RESEARCH.md#pt-br) · [Licenças](../../LICENSING.md#pt-br)
