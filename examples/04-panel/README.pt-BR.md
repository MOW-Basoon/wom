# 04 · Quando um identificador em branco exige nova consulta?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

A proporção de “sim” aumentou entre as pessoas que de fato participaram das duas ondas? Em cada onda as três linhas correspondem a A, B e uma pessoa com identificador em branco. Os vínculos de A e B estão confirmados. Nenhuma das linhas sem identificação pertence a A ou B. Elas podem representar a mesma pessoa ou pessoas distintas. Pressupomos uma fonte externa capaz de confirmar o vínculo.

**Uma única correção muda o que precisamos perguntar.** Se 1 significa “sim” nas duas ondas, considere `000 → 010`. Se forem pessoas distintas, os dois pares confirmados dão um aumento de 1/2. Se for a mesma pessoa, há três pares e o aumento é de 1/3. Sabemos que houve aumento, mas sua magnitude exige confirmar o vínculo. Corrigindo apenas a última resposta da primeira onda, obtemos `001 → 010`. Agora a mudança é 0 se for a mesma pessoa. Até a direção exige confirmação.

## Verificar a resposta e o código separadamente

`?` representa não resposta. Um 0 registrado pode significar “sim”. Se 0 significa “sim” nas duas ondas e as três pessoas são as mesmas, `000 → 00?` admite −1/3 e 0. Subtraímos a proporção anterior da posterior. Imputar “não” dá −1/3. Preencher com o código original 0 dá 0. Quando se retira o pressuposto de imputação, a pergunta condicional é retirada e as duas possibilidades originais permanecem.

Cada resposta ausente pode ser “sim” ou “não” de forma independente. O aumento é confirmado se todas as diferenças possíveis forem positivas, refutado se todas forem menores ou iguais a 0 e fica em aberto nos demais casos. Em `000 → 01?`, com 1 significando “sim”, o aumento é certo mesmo sem confirmar o vínculo. As mudanças possíveis são 1/3, 1/2 e 2/3.

[panel.py](panel.py) · [paired.sql](paired.sql) · [compare.py](compare.py) · [questions.py](questions.py)

## Quais campos foram consultados primeiro?

Há 729 maneiras de atribuir 0, 1 ou um valor ausente a 6 respostas. Combinar cada uma com as 8 configurações do vínculo e dos 2 códigos de “sim” gera 5.832 casos. O Python enumerou todas as formas de completar as respostas. Para cada hipótese de vínculo, o SQLite calculou a diferença entre as contagens observadas de “sim” e contou as respostas ausentes em cada onda. Para obter os extremos, subtraímos da diferença o número de ausências da primeira onda e, separadamente, somamos o da segunda. Dividir cada inteiro do intervalo pelo número de pares dá o mesmo conjunto da enumeração. Usamos a união dos resultados das hipóteses de vínculo.

Só se pode perguntar pelo vínculo e pelos dois códigos. Não coletamos novamente as respostas ausentes. Cada configuração tem o mesmo peso. O método em bloco escolhe o menor conjunto suficiente de campos antes de receber respostas. O sequencial escolhe o próximo campo após cada resposta, minimizando o total de consultas. Os empates dão prioridade ao vínculo, ao código anterior e ao posterior, nessa ordem. A unidade é um campo verificado. As duas últimas colunas detalham o total sequencial.

| Objetivo | Todos os campos | Mínimo em bloco | Sequencial | Completos, 512 | Com não resposta, 5.320 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Aumento | 17.496 | 13.536 | 8.880 | 784 | 8.096 |
| Mudança pontual ou indeterminada | 17.496 | 2.784 | 2.192 | 1.232 | 960 |
| Todas as mudanças possíveis | 17.496 | 16.168 | 13.992 | 1.232 | 12.760 |
| Aumento após imputação | 17.496 | 11.072 | 7.424 | 784 | 6.640 |
| Mudança pontual após imputação | 17.496 | 16.096 | 13.328 | 1.232 | 12.096 |

Em 5.000 casos, conhecer o vínculo e os dois códigos não permite determinar uma única mudança. Poder responder “indeterminada” reduz as consultas. Com respostas completas, a mudança pontual exige mais verificações do que a direção.

## Após correções e retiradas

Na série principal, corrigimos ou completamos separadamente a resposta anterior de A e a posterior da linha sem identificação. Retiramos a resposta posterior de B quando observada e trocamos as respostas anteriores de A e B apenas quando diferem. Os demais experimentos utilizam outras alterações.

[updates.py](updates.py) · [library.py](library.py) · [preserve.py](preserve.py)

Aplicamos separadamente correções, inclusões e retiradas de respostas, troca dos valores anteriores de A e B, revisões ou retiradas da evidência de vínculo e codificação, retirada da imputação e mudança de nome. Avaliar 5 objetivos separadamente nas mesmas 66.096 mudanças gera 330.480 testes dependentes. Retiramos 11.664 avaliações ligadas ao pressuposto retirado. Nas 318.816 restantes, perguntar do zero exigiu 458.520 verificações de campos. Com as respostas ainda válidas, foram 100.220, das quais 56.944 foram novas verificações de versões alteradas e 43.276 foram primeiras consultas.

Ignorar as mudanças de versão produziu 40.280 erros. Outras 16.816 respostas coincidiram sem evidência atual suficiente. Os três métodos receberam os dados atuais e os avisos de correção. Aplicamos a mesma regra de seleção aos dados em Python e a um registro JSON com a mesma informação. As respostas e a ordem de consulta coincidiram. A comparação não demonstra superioridade da representação comum.

| Informação mantida | Avaliações com recálculo | Resultados condicionais recalculados |
| --- | ---: | ---: |
| Uma resposta e os campos verificados | 160.104 | 384.692 |
| Também as condições que dão essa resposta | 155.548 | 361.488 |
| Oito resultados condicionais | 69.200 | 218.148 |

A primeira contagem inclui as avaliações que recalcularam pelo menos um resultado condicional. A segunda conta os resultados condicionais recalculados para planejar as consultas. Mesmo guardando oito resultados, em 36.918 avaliações a resposta final permaneceu igual após o recálculo. Não se conclui que todos esses cálculos pudessem ter sido dispensados de antemão. Não medimos custos de armazenamento e validação nem tempo de trabalho humano.

Das 56.944 novas verificações com a regra sequencial original, 15.428 eram do vínculo, 13.964 do código anterior e 27.552 do posterior.

**Um total menor pode ocultar sequências individuais mais longas.** Suponha que o código anterior de “sim” seja 0, o posterior seja 1 e as pessoas sem identificação sejam distintas. Após verificar apenas o código anterior em `000 → 001`, corrigimos os dados para `100 → 001`. Começando do zero, basta perguntar pelo código posterior. Se mantivermos a primeira resposta e priorizarmos o vínculo no empate, perguntamos pelo vínculo e pelo código posterior. Isso ocorreu em 114 testes. [Priorizar no empate a ordem que seria usada do zero](priority.py) reduziu o número a 0 e elevou o total de 100.220 para 100.276. Inicialmente apenas o código posterior tinha reedições sem mudança de valor. Em outra comparação de 174.960 mudanças de versão com a mesma quantidade de inversões e reedições sem alteração para cada um dos três campos, as duas regras exigiram 99.616 verificações.

## Um atalho que falha na segunda alteração

[chains.py](chains.py) · [notice.py](notice.py) · [complement.py](complement.py)

Considere 1 como “sim” e as duas linhas sem identificação como pessoas distintas já confirmadas. Em `000 → 001`, corrigir para 0 a última resposta da segunda onda não altera os dois pares atuais. Se depois o vínculo for corrigido e a pessoa for a mesma, é preciso incluir o terceiro par. A tabela antiga indica aumento por engano. A mudança real é 0. Em 8.560 testes, a reutilização tinha sido verificada para uma hipótese apenas. Tratar todas as hipóteses como atuais gerou 6.838 erros após a correção do vínculo e 4.598 após a retirada da evidência do vínculo.

Em 116.640 mudanças de versão, informar apenas qual campo foi revisto levou a 70.112 consultas adicionais. Incluir sempre o novo valor ou uma regra de transformação confiável reduziu as consultas para 13.072 nos dois casos. Em contrapartida, todos os 116.640 avisos receberam informação adicional. Supor que toda versão nova inverte o valor binário anterior produziu 13.632 erros.

Inverter ao mesmo tempo os dois códigos de “sim” troca o sinal de cada diferença possível nos dados originais. Ao imputar “não”, a nova diferença é (número de respondentes posteriores − número de respondentes anteriores) / número de pares − diferença antes da inversão. A mera troca de sinal falhou em 1.832 de 2.916 comparações. Com as contagens de respondentes das duas ondas em cada hipótese de vínculo e os resultados numéricos de quatro condições, reconstruímos as outras quatro.

## E se a tabela atual completa não estiver disponível?

Antes o destinatário recebia a tabela corrigida completa. No [experimento com alterações parciais](patches.py), mantêm-se as contagens e as duas respostas sem identificação e recebe-se o aviso de retirada da primeira resposta de A. Os painéis `010 → 010` e `100 → 010` tinham os mesmos resumos e oito resultados idênticos. Se as pessoas sem identificação são distintas e 1 significa “sim”, após a retirada o aumento é refutado no primeiro e fica em aberto no segundo.

Substituir a primeira resposta de A por outro símbolo gerou 1.458 mudanças em 8 condições cada. Em 1.232 dos 11.664 casos, as mesmas informações admitiam vereditos distintos sobre o aumento. São casos ambíguos, não erros observados. Recuperamos todos os resultados com o valor anterior confiável ou com um bit que indica se o valor de A vem primeiro ou depois ao ordenar as respostas anteriores de A e B segundo `0, 1, ?`. No empate, usa-se a primeira posição. Isso basta para alterar apenas a resposta de A nessa onda entre duas pessoas fixas.

**Avaliação do projeto.** As ferramentas existentes permitiram selecionar consultas e verificações. Tivemos de definir a população, as alterações confiáveis e o tratamento das afirmações retiradas. Um resumo das proporções do grupo não permite saber quem passou de “não” para “sim”. O experimento não demonstra que seja necessária uma linguagem independente.

## Como reproduzir

Execute o [programa](check.py) nesta pasta. Testado com Python 3.12.10 e SQLite 3.49.1 usando apenas a biblioteca padrão. A execução padrão cobre exemplos e consultas iniciais. A completa inclui correções e transferências.

```sh
python -B check.py
python -B check.py --full
python -B crosscheck.py
python -B report.py
```

## Projeto, execução e verificações

Imputar “não” atribui esse significado a uma resposta ausente. Contamos os campos verificados sem medir o tempo das pessoas. Comparamos Python e SQLite nos mesmos dados simulados. Os dados e o código são originais. Ao citar, indique o exemplo 04 e o commit. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#pt-br)

[Verificações compartilhadas](REPORT.md#pt-br) · [Índice de afirmações](claims.tsv) · [RESEARCH](../../RESEARCH.md#pt-br)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados e os programas e comparou na íntegra o texto principal e o suplemento nos cinco idiomas. Outro revisor com a mesma configuração é responsável pela reprodução e pela conferência dos documentos da edição integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

No rascunho anterior, esse revisor recalculou a primeira tabela e comparou as definições, essa tabela e sua primeira interpretação nos cinco idiomas. Somente em coreano leu na íntegra as seções restantes e o suplemento. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários. A sintaxe de wom continua em discussão.
