# O modelo mantém a vantagem sem a hipótese de arredondamento?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

O modelo pode manter a vantagem mesmo quando é preciso trocar as evidências citadas. Neste exemplo, R e Julia realizam operações de ponto flutuante binário na mesma ordem. A concordância mostra que o cálculo é reproduzível nos dois ambientes. Ela não comprova de modo independente a validade da aritmética.

## Quais rótulos são corrigidos?

A tabela 4 do artigo citado abaixo apresenta os percentuais de acertos de 2004, 2005 e 2006. Os valores são 56% e 69%, 60% e 70%, e 50% e 72%, respectivamente. Simulamos 200 artigos por ano. O primeiro percentual corresponde à previsão constante da classe majoritária nos dados de treinamento e o segundo ao modelo. Escolhemos o exemplo porque várias contagens inteiras podem produzir os mesmos percentuais publicados.

No primeiro ano, supomos que predominavam artigos citados nos dados de treinamento. Contam apenas as citações recebidas nos 3 anos após a publicação. Em 12 artigos classificados corretamente como não citados no registro inicial, identificam-se mais tarde citações desse período. Corrigimos os rótulos de referência e mantemos as previsões. Inicialmente o modelo acertava os P artigos citados e T artigos ao todo, superando ambas as previsões constantes. Após a correção, temos as seguintes contagens.

- Modelo  `T − 12`
- Sempre citado  `P + 12`
- Sempre não citado  `188 − P`

O modelo continua superando estritamente as duas referências se e somente se T − P > 24. Não verificamos se houve omissões reais de citações nem como os autores calcularam as pontuações.

## Quais evidências continuam sustentando a conclusão?

Supomos que a mesma função de exibição nunca diminui o percentual quando o número de acertos aumenta. Se 113 resulta em 57%, P para o percentual publicado de 56% é no máximo 112. Com arredondamento para o inteiro mais próximo, T para 69% é no mínimo 137. A diferença mínima de 25 garante a vantagem.

Com a retirada da premissa de arredondamento, essa resposta já não basta. Se já se obteve 68% para 136, citar as duas respostas recupera o limite inferior. Caso contrário, suspende-se o julgamento. Se chegar a resposta adicional, citam-se as duas. Se a premissa voltar a valer sem nova resposta, citam-se a resposta inicial e a premissa restabelecida.

Por outro lado, se houver confirmação direta de que 113 resulta em 56% e 137 em 69%, pode ocorrer empate com 125 acertos após a correção. Esse contraexemplo invalida a garantia sem determinar as contagens originais.

Só se declara vantagem se ela valer em todos os casos compatíveis com as respostas e as premissas vigentes. Para citar um empate são necessárias as duas respostas diretas. Nos demais casos, suspende-se o julgamento. A possibilidade de empate impede garantir a vantagem mesmo quando faltam evidências para citá-lo.

## O que se conta como registro?

Usamos 5 geradores. Três arredondam valores exatamente a meio caminho para cima, para baixo ou para o inteiro par. Dois fazem a divisão primeiro. O destinatário também admite outras funções não decrescentes. Os 16 subconjuntos correspondem às respostas para 113, 114, 136 e 137. Com a premissa válida, o desvio máximo é de 0,5 ponto percentual.

| Antes e depois da retirada da premissa | Ocorrências | Observações distintas |
|---|---:|---:|
| Registros iniciais | 80 | 32 |
| Com decisão inicial | 36 | 20 |
| Mesmo contraexemplo de empate | 4 | 4 |
| Vantagem mantida com outras evidências | 16 | 8 |
| Julgamento sobre a vantagem suspenso | 16 | 8 |

Agrupamos os registros pelas posições e valores das respostas e pela validade da premissa, sem distinguir os nomes dos geradores. Ambas as colunas descrevem os mesmos dados. Das 160 ramificações com uma resposta adicional, 20 já tinham decisão. Das 140 pendentes, 40 foram resolvidas e 100 continuaram pendentes. As 240 trajetórias, incluindo as que não acrescentam respostas, não estimam frequências reais.

Preferimos citar menos respostas e, em caso de empate, as primeiras posições. Omitimos a premissa quando dispensável. As 10.240 propostas combinam geradores, subconjuntos recebidos e citados, validade e uso da premissa, e garantia de vantagem ou o empate especificado. Em 207 propostas, as evidências foram suficientes. Entre as recusadas, 1.585 apresentavam a resposta correta, mas citavam respostas não recebidas ou tinham fundamentação insuficiente.

## O que é possível reproduzir?

Para a sequência completa, os pares de contagens compatíveis com os percentuais de cada ano e a vantagem no primeiro ano, comparamos os resultados obtidos em (1, 3, 115), (1, 3, 29) e (1, 29), respectivamente, com o cálculo completo. Nas duas linguagens, duas fórmulas que partem da taxa de erro divergiram do arredondamento para o par em 85 e 91. Os 4 erros de identificação da sequência completa correspondem ao mesmo padrão. Os pares e a vantagem foram identificados corretamente. Novas implementações exigem nova validação.

Na raiz do repositório, o primeiro comando confere decisões e evidências com Python 3.12 e SQLite e reconstrói as colunas de referência. O segundo requer Rscript 4.6.2 e Julia 1.13.6 no PATH. Ele confere diretamente 201 linhas e 7 colunas de saída por ambiente. A verificação automática padrão não executa o segundo comando.

```sh
python -X utf8 -B studies/rounding/check.py
python -X utf8 -B studies/rounding/check.py --native
```

Se os resultados salvos estiverem ausentes ou divergirem, a verificação falha. O índice abrange mudanças nas evidências, propostas de citação e comparação aritmética, nessa ordem. Não avaliamos a autenticidade das entradas, o tempo ou os erros de usuários reais nem a necessidade de uma sintaxe independente. As ferramentas existentes permitiram especificar o escopo e conferir as evidências citadas.

[claims.json](claims.json) · [results.json](results.json) · [Python](check.py) · [SQLite](bounds.sql) · [SQL](support.sql) · [ports.py](ports.py) · [R](counts.R) · [Julia](counts.jl)

## Fonte e contribuições

Dani Yogatama, Michael Heilman, Brendan O’Connor, Chris Dyer, Bryan R. Routledge & Noah A. Smith (2011). [Predicting a Scientific Community’s Response to an Article](https://aclanthology.org/D11-1055/). *EMNLP*, 594–604, §2.2, §5.3.

wom contributors (2026) · [CITATION.cff](../../CITATION.cff) · [LICENSE](../../LICENSE) · [LICENSING](../../LICENSING.md#pt-br)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

O pesquisador solicitou a comparação com ferramentas existentes. As correções simuladas e os critérios de verificação foram elaborados para este estudo. Uma sessão do OpenAI Codex Desktop fez o projeto, a implementação, a tradução e a conferência do próprio trabalho. Outra sessão do mesmo modelo revisou os cálculos e as correções anteriores. O Anthropic Claude Code apontou a necessidade de contar observações distintas e os limites da aritmética compartilhada. A revisão não incluiu o programa integrado nem os textos completos em cinco idiomas. Não houve revisão humana. A revisão separada desta edição abrange a reprodução das verificações integradas e a comparação do significado dos cinco textos.

[wom](../../README.pt-BR.md) · [RESEARCH](../../RESEARCH.md#pt-br)
