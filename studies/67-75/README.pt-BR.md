# 67–75 · O que perguntar de antemão e o que conferir depois

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

É possível reutilizar uma conclusão após uma correção? Seus fundamentos podem mudar mesmo quando o resultado permanece igual. Além disso, cada par de respostas pode ser compatível sem que as três o sejam ao mesmo tempo. Examinamos essas questões com regras de comunicação e pesquisas de indicação simuladas.

## 67·68 · E se faltar uma resposta?

As verificações S e N valem 1 em caso de aprovação. Há 15 partições dos estados originais z=2N+S conforme os registros anteriores. Numeramos os grupos a partir de 0 por ordem de ocorrência e lemos seus rótulos na ordem dos estados como um número de quatro algarismos na base 4. Se o alvo f for 0, marcamos S como aprovada, e se for 1, N, mesmo que já estivesse aprovada. Se o bit 2z+f da regra p estiver ativo, informamos se os valores agora diferem. Caso contrário, o destinatário fica sabendo que a resposta foi retida. Há 256 regras.

O destinatário conhece a regra. Ela é rejeitada se alguma mensagem identificar de forma única um estado original antes ambíguo. Antes de construir a tabela, fixa-se se o destinatário também saberá o alvo da correção. O analista desconhece a partição fixa e só pode perguntar se uma regra específica é permitida. As respostas são exatas e as perguntas têm o mesmo custo. O objetivo é recuperar todas as decisões. Os pesos 75·45·45·77 são positivos e não afetam a possibilidade de novas identificações.

| Alvo informado | Mínimo fixo | Mínimo adaptativo no pior caso | Mínimo fixo se faltar uma posição |
|---|---:|---:|---:|
| Não | 5 | 4 | 7 |
| Sim | 6 | 6 | 12 |

Buscamos colunas que distingam cada par das 15 partições. Na estratégia adaptativa, ambos os ramos precisam funcionar. Só agrupamos divisões que deixam o mesmo conjunto após uma resposta afirmativa. Sem informar o alvo, cada uma de 4 perguntas fixas teria de separar as partições em grupos de 7 e 8. As combinações possíveis distinguem no máximo 9 partições. Com o alvo informado, os únicos tipos de coluna que separam a partição 20 de seis alternativas específicas são todos distintos.

Se a posição ausente é conhecida e a ausência não dá pistas, é necessário e suficiente que cada par difira em pelo menos duas posições. Sem informar o alvo, a busca exaustiva por ramificação descartou o comprimento 6. Com o alvo informado, são necessárias duas posições por tipo indispensável. A perda de um tipo inteiro, como o das regras 64·128·192, impede distinguir as partições 20 e 1. Os exemplos usam o menor par ambíguo em ordem lexicográfica. Sem informar o alvo, de 75 inversões de uma resposta na lista fixa mínima escolhida, 36 produziram outro registro admissível. A coerência não garante veracidade nem anonimato.

[67](policies.py) · [68](policies.py)

## 69·70 · Reutilização de conclusões e explicações

A, B, C e D indicam outra pessoa ou ninguém. Há 256 configurações. A e D indicam B e B não indica ninguém. Primeiro, diante da não resposta de C, supomos que C não indicou ninguém. Retiramos apenas essa suposição e depois observamos que C indica B. Perguntamos se B recebe exatamente duas indicações (E) e se ocupa a liderança isolada (T). Se todas as configurações compatíveis concordam, a resposta está determinada. Se cabem os dois valores de verdade, ela fica em aberto.

Variamos o subconjunto de evidências e os exemplos para cada resposta possível. De 1248 relatórios, 6 reproduziram o registro de referência. Incluindo esses, 73 preservaram o conjunto de respostas possíveis e forneceram exemplos compatíveis com todos os dados. Uma observação e uma imputação para C têm origens distintas mesmo quando coincidem.

Cruzar 6 estados de C com a mudança de, no máximo, outra resposta gera 78 entradas. Das 5694 comparações, 1931 mantiveram a conclusão. Se estava determinada, basta que os dados novos impliquem as restrições selecionadas anteriormente e admitam alguma configuração. Se estava em aberto, basta que os dois exemplos continuem possíveis. Essas condições suficientes confirmaram 328 casos. Os outros 1603 mantiveram a conclusão sem que a verificação bastasse para confirmá-la.

O suplemento de 70 fixa um relatório por etapa e pergunta nas 468 células. Nas 96 seleções com as mesmas quantidades de evidências e de exemplos, todo aumento de 40 células verificadas para o máximo de 41 ganhou 5 e perdeu 4. O máximo sem perdas foi 40.

[69](study-69/check.py) · [70](study-70/check.py) · [70-cost](study-70-cost/compare.py)

## 71·72 · Quais registros cada pergunta citou?

Combinamos citações anteriores com mudanças especificadas, entre elas manutenção, reemissão, retirada e substituição, em 1728 casos com duas perguntas avaliadas separadamente. Das 3456 células, 1089 mantiveram a conclusão mas perderam alguma citação. Em contrapartida, 84 mudaram de conclusão sem perder citações. Todas tinham listas de citações vazias no início.

A permissão de calcular e a de citar são distintas. Na última etapa G pergunta se B recebe pelo menos duas indicações. Citar ABC para G e BCD para T ou trocar as listas mantém as frequências por item. Proibir a citação de A somente em G afeta relatórios distintos. Com três citações por pergunta e mudanças em até duas permissões, dos 2064 casos as frequências não permitiram localizar as citações invalidadas em 1152. Com E e T a lista de E era fixa e os 516 casos foram resolvidos.

[71](study-71/check.py) · [72](study-72/check.py)

## 73·74 · Respostas ocultas e coerência conjunta

Admitimos novamente todas as respostas válidas. V é visível. Só quem pesquisa vê H e usa o valor no cálculo. D fica fora do cálculo e deixa todos os valores permitidos em aberto. No máximo duas posições são H ou D. Para cada configuração de H, o destinatário varia D e obtém a conclusão de quem pesquisa. Dos 3456 registros de uma pergunta, 762 não permitiram identificar uma conclusão única. Pode ser impossível verificar se o resultado comunicado ficou em aberto.

Verificamos E, G e T com uma mesma configuração de H. B indica A, D indica B e as respostas de A e C são H. Cada par em “não, sim, não” é possível. Mas as duas primeiras respostas exigem que B receba três indicações, de modo que T precisa ser afirmativa. O cruzamento de 1152 registros com 27 combinações de conclusões gerou 31104 casos, incluindo 9 que passaram por todas as verificações aos pares sem serem possíveis em conjunto.

[73](study-73/check.py) · [74](study-74/check.py)

## 75 · Antes de mudar as regras da pesquisa

Variamos o tamanho da lista de 4 a 6 pessoas, quem pode indicar e o limite individual de 1 ou 2 indicações. B precisa liderar isoladamente se receber pelo menos três indicações? Das 224 condições, 136 tornavam a premissa impossível. Entre as restantes, 44 satisfaziam a implicação e 44 admitiam contraexemplos. Se A e D indicam cada um B e C, B indica C e C indica B, há empate em três. A verificação conjunta das contagens de B e de cada concorrente detectou esse caso. Ela não comprova a veracidade do limite declarado.

[75](study-75/check.py)

## Reprodução e escopo

Execute na raiz do repositório com Python 3.12 e o SQLite incluído. O SQL confere as decisões e combinações. O Python busca os mínimos de perguntas. Também se recalculam os resultados intermediários armazenados usados como entradas. Quando as somas de verificação do código e os resultados completos coincidem, o programa emite JSON e retorna código de saída 0. Se faltar o arquivo de resultados ou houver discrepância além das quebras de linha, termina com código 1 sem emitir resultados.

```sh
python -X utf8 -B studies/67-75/check.py
```

[check.py](check.py) · [claims.json](claims.json) · [results.json](results.json)

wom contributors (2026). Estudos 67–75, revisão 1. Dados simulados e código próprios deste repositório. Não há amostra de pesquisa nem período de observação. Não avaliamos a veracidade das declarações, frequências reais, tempo de trabalho humano ou a necessidade de uma linguagem independente. A sintaxe e o compilador continuam em aberto.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Uma sessão realizou o desenho do estudo, a implementação, os rascunhos em cinco idiomas e a autoverificação. Outra sessão do mesmo modelo revisou os cálculos originais e a correção de 67. O programa de entrada integrado e o guia também são objeto de revisão separada com a mesma configuração.

Anthropic Claude Code · `claude-opus-5-6` · `high`

Revisou os experimentos e resumos originais e recalculou separadamente os principais resultados. A revisão não abrangeu o novo programa de execução conjunta nem os cinco textos integrais. Não houve revisão humana.

[Início](../../README.pt-BR.md) · [RESEARCH](../../RESEARCH.md#pt-br) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#pt-br)
