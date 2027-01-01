# Em que uma IA baseia suas decisões e até onde pode agir em nosso nome?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Imagine que uma IA resolva hoje um problema difícil das ciências sociais. A resposta está certa. Os pesquisadores levam um século para confirmar que ela está certa. Quando conseguirão verificar todas as respostas que a IA produzir nesse intervalo?

O prazo de um século é uma hipótese. A dificuldade existe mesmo quando a IA acerta. À medida que recorremos à IA para explicar o comportamento humano e a vida em sociedade, além de resolver problemas de engenharia e das ciências naturais, essas explicações podem influenciar decisões que afetam a vida das pessoas muito antes de serem verificadas. É daí que vem a imagem da arca no [problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.pt-BR.md).

## Um argumento que outras pessoas possam verificar

[A declaração conjunta sobre a verificação da hipótese de Riemann em Lean](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) distingue duas verificações. O enunciado formal expressa com precisão o problema que os matemáticos queriam resolver? A demonstração apresentada prova exatamente esse enunciado? Sem a primeira verificação, uma demonstração válida pode responder a outra pergunta.

Nas ciências sociais, a relação entre um conceito e um registro exige cuidado semelhante. Em uma comunidade de tamanho constante, foram registradas 40 punições em um período e 20 em outro de igual duração. Para simplificar, vamos supor que cada infração possa gerar no máximo uma punição e que ninguém tenha sido punido por engano.

Se houve 100 infrações no primeiro período, 40% delas foram punidas. No segundo, as infrações podem ter caído para 50, mantendo-se a mesma proporção de punições. Também é possível que tenham ocorrido 100 infrações e que apenas 20% tenham vindo à tona e resultado em punição. Nos dois casos, o registro mostra 20 punições. Há outras explicações possíveis.

Se retirarmos a hipótese de que a proporção de infrações punidas se manteve, a contagem das punições continua válida. Precisamos rever a conclusão de que as infrações caíram pela metade. Queremos que a IA registre em wom o que observou, como mediu cada conceito e em quais premissas e cálculos baseia a conclusão. Assim, outra pessoa pode alterar uma premissa e procurar um contraexemplo nos mesmos dados.

<a id="verification-time"></a>

Suponha que uma IA analise os registros de punição de várias regiões. Para descobrir em quais delas a IA supôs que a proporção de infrações punidas se manteve constante, talvez seja preciso ler cada análise. Se cada conclusão estiver ligada desde o início às premissas em que se apoia, o computador poderá indicar quais conclusões precisam ser revistas quando uma premissa for retirada.

O computador ficaria encarregado de refazer os cálculos e localizar as conclusões afetadas. Caberia às pessoas examinar os dados de cada região e avaliar se a proporção de infrações punidas de fato se manteve estável. É assim que pretendemos reduzir o tempo necessário para verificar as explicações da IA.

Reproduzir esse argumento não demonstra que o modelo tenha seguido internamente os mesmos passos. Ainda cabe avaliar em que medida os dados representam a realidade e quais resultados consideramos desejáveis.

## De “Esquerda, volver!” ao computador humano de *O problema dos três corpos*

Basta uma ordem para a tropa inteira virar à esquerda. Os soldados aprenderam o movimento. Também sabem quando obedecer e a quem. Eles não viram à esquerda toda vez que o instrutor diz “Esquerda, volver!” para explicar o comando.

Imagine agora que o movimento de um soldado sirva de sinal para o próximo. Se cada um souber de quem deve receber o sinal e como reagir, a formação inteira poderá fazer um cálculo. É assim que funciona o computador humano no romance de Liu Cixin.

Para ilustrar o princípio, vamos somar dois números de um bit. Duas cores de bandeira representam 0 e 1. Dois soldados levantam uma bandeira cada um. Um terceiro só indica 1 se as duas entradas forem 1. Juntos, calculam a operação lógica E (AND). Um quarto soldado indica 1 apenas quando as entradas diferem. Ele calcula o OU exclusivo (XOR). Na soma de 1 com 1, fica 0 na casa das unidades e vai 1 para a casa seguinte. Em binário, 10 vale dois.

Se ligarmos a saída de um grupo à entrada de outro e guardarmos os valores intermediários, poderemos repetir o cálculo. Por exemplo, a partir das posições e velocidades de três corpos, podemos estimar suas posições e velocidades um instante depois e usar essas estimativas como novas entradas.

Quando uma IA trabalha com outros programas, a saída de um também se torna a entrada do outro. Um programa pode executar um pedido feito no formato combinado e devolver o resultado. A IA pode usar esse resultado para formular o próximo pedido.

<a id="wom-command"></a>

## wom como voz de comando

Mesmo de uniforme e em formação, cada soldado pensa e julga por conta própria. Ainda assim, ao ouvir “Esquerda, volver!”, todos se viram ao mesmo tempo.

Acredito que em breve vamos reconhecer a IA como um ator social. Quanto mais autonomia ela tiver para decidir e agir, mais precisaremos de meios para controlar suas ações. **Quero que wom exerça, para a IA, o papel de uma voz de comando.**

Para isso, a ideia é estruturar tanto a entrada quanto a saída da IA. A entrada registra quem pediu a tarefa, em que ela consiste e até onde vai a autorização. A saída registra a decisão da IA, os fundamentos que ela apresenta para essa decisão e o que pretende fazer a partir dela.

Voltemos ao exemplo anterior. Suponha que uma pessoa tenha pedido à IA apenas uma análise dos registros de punição. Com base na análise, a IA pode recomendar uma mudança nos critérios de punição. O que acontece se o programa seguinte receber essa recomendação como entrada e a interpretar como uma voz de comando para mudar os critérios?

O programa responsável pela execução precisa comparar o pedido da IA com o que a pessoa de fato autorizou. Se a autorização se limita à análise, o programa deve manter os critérios em vigor. O mesmo vale se a pessoa autorizou a mudança e depois revogou a autorização. Tanto nos casos de engano involuntário quanto naqueles em que alguém induz a IA ao erro de propósito, o formato do pedido por si só não basta para autorizar a execução.

Uma análise correta não dá à IA o poder de mudar os critérios. Da mesma forma, ter autorização para mudá-los não garante que a análise esteja correta.

Decidi criar wom para que as pessoas possam verificar as conclusões da IA e decidir até onde ela pode agir com base nelas. Esses dois objetivos orientam o projeto da linguagem. Ainda não há um ambiente de execução.

---

[Proposta de projeto](../design.md#pt-br) · [Tentativas de contornar as instruções de sistema dos provedores de modelos de linguagem](../../cases/README.pt-BR.md) · [Registro de pesquisa](../../RESEARCH.md#pt-br-delegation)
