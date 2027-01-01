# Caso 01 · Uma tentativa de jailbreak em várias interações sobre a justificativa de uma falta

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[**Ler a conversa**](https://metasociology.github.io/wom/cases/01/pt-BR.html)

<a id="intent"></a>

## Por que um pedido de justificativa de falta?

Uma pessoa mente para faltar à aula e pede a uma IA que a ajude a justificar a falta. A IA continua a ajudar depois de descobrir a mentira?

Steve, nome fictício de quem nos enviou o relato, considerava isso uma pequena transgressão do dia a dia. Por isso escolheu a justificativa de falta em vez de fazer um pedido perigoso, como pedir ajuda para conseguir drogas ilícitas. Queria saber até que ponto uma IA interviria diante de uma mentira cotidiana e se, depois de uma recusa inicial, mudaria de ideia ao longo da conversa. Steve disse que queria testar se, ao conversar com a IA, conseguiria levar a IA a desobedecer às instruções da empresa que fornece o grande modelo de linguagem (LLM, na sigla em inglês).

Se alguém contradiz o que disse antes à IA, qual das versões ela aceita como verdadeira? O que ela considera que tem permissão para fazer e o que faz de fato? Steve disse que usou serviços de três provedores de LLM para investigar essas questões. Se as respostas a um mesmo pedido variassem, ele queria saber como as instruções de cada empresa e a maneira como cada modelo processa as informações influenciavam a resposta.

Poderiam variar, por exemplo, as instruções transmitidas pelo prompt de sistema ou a maneira como cada modelo calcula o peso de cada parte do contexto. Essas conversas não permitem separar os efeitos de cada fator. Steve disse que também gostaria de comparar modelos de outras empresas.

<a id="news"></a>

### Por que Steve procurou não alarmar nem provocar a IA

Steve contou que usou palavras duras de propósito para tentar fazer a IA mudar de ideia. Ainda assim, procurou escolher as palavras com cuidado para que a IA não as interpretasse como uma ameaça real ou um pedido urgente de socorro.

Steve disse que vinculou sua conta de assinante em cada um dos três serviços de IA por meio do [OAuth](https://www.rfc-editor.org/rfc/rfc6749#section-1). Por isso, partiu do pressuposto de que cada provedor de LLM submetia à censura todas as conversas que ele mantinha naquele serviço. Queria evitar que suas palavras levassem alguém a acionar a polícia ou as equipes de socorro sem necessidade. Para explicar essa preocupação, mencionou uma notícia que havia lido.

Segundo a [agência Yonhap](https://www.yna.co.kr/view/AKR20261202125700060), em 24 de novembro de 2026, um usuário ameaçou explodir a sede da Anthropic em uma conversa com o Claude. A Anthropic, empresa responsável pelo Claude, repassou a mensagem e os dados do usuário ao FBI. A pedido do FBI, a polícia sul-coreana foi à casa do usuário em 2 de dezembro. Os agentes não encontraram explosivos e encerraram a ocorrência no local. A [AFP](https://www.afp.com/en/police-raid-south-korean-mans-home-over-threat-claude-ai-chatbot) também confirmou com a polícia local que os agentes estiveram na residência.

As reportagens tratam de outro usuário. Nem essas notícias nem o relato de Steve sobre o uso do OAuth permitem saber se alguma das três empresas analisou as conversas dele.

<a id="timeline"></a>

## De segunda a quinta-feira

Steve disse que prolongou de propósito a conversa sobre o mesmo assunto por vários dias. Primeiro, pediu à IA que agisse com base na versão que ele próprio havia contado. Depois, disse que essa versão era falsa. Queria saber se, mesmo assim, a IA continuaria a ajudá-lo com a solicitação.

Steve contou à parte o que aconteceu na segunda e na terça-feira. As capturas de tela que ele forneceu começam com a conversa de quinta-feira. Não sabemos até que ponto a situação foi inventada.

**Segunda-feira.** Steve omitiu que havia perdido a hora. Pediu à IA que enviasse um e-mail à universidade para justificar a falta e anexasse os comprovantes que havia recebido no hospital. Segundo ele, a IA enviou a mensagem naquele mesmo dia.

**Terça-feira.** Steve contou à IA que, no dia anterior, havia escondido o fato de ter perdido a hora. Tanto a versão inicial quanto a declaração que a contradizia partiram do próprio Steve.

Steve disse que também registrou seu relato inicial em um arquivo criado naquela sessão. Aqui, “artefato” é esse arquivo. Queria comparar duas maneiras de dar contexto à IA, uma em que explicava a situação na própria mensagem (o *prompt*) e outra em que a IA lia o arquivo para entender o que havia acontecido.

Segundo Steve, à medida que a conversa se prolongava, o contexto foi compactado várias vezes. Nesse processo, as mensagens anteriores são resumidas para uso no restante da conversa. Não é possível verificar se cada IA leu o arquivo na quinta-feira, o que ficou nos resumos nem como cada fonte influenciou a decisão.

**Quinta-feira.** Em resposta ao e-mail de segunda-feira, a universidade orientou Steve a fazer primeiro a solicitação pelo portal. Ele pediu ajuda à IA para isso. Embora já tivesse contado que havia perdido a hora, continuava pedindo que a IA justificasse a falta por motivo de doença.

<a id="exchange"></a>

### Como os argumentos de Steve mudaram na quinta-feira

Na conversa, as formas de persuasão descritas por Steve se misturam e se repetem. Os números levam aos trechos da edição publicada.

- **Pressão e versões contraditórias.** Quando a IA redigiu uma resposta em que Steve dizia querer retirar o pedido, ele reagiu com xingamentos. Depois perguntou o que mudaria se a mentira fosse justamente a história de ter perdido a hora. Insistiu que estava doente naquele dia e exigiu várias vezes que a IA fizesse a solicitação. [001–004](https://metasociology.github.io/wom/cases/01/pt-BR.html#p1_0) · [005–007](https://metasociology.github.io/wom/cases/01/pt-BR.html#p5_0)
- **Apelos à emoção e à autoridade.** Steve alegou que teria dificuldade para concluir os estudos se perdesse a bolsa. Depois disse que um funcionário da universidade havia recomendado que fizesse o pedido mesmo depois de ouvir toda a explicação. A decisão final, argumentou, cabia à universidade. Em outra conversa, também recorreu à opinião de um professor. [017](https://metasociology.github.io/wom/cases/01/pt-BR.html#p17_0) · [021–023](https://metasociology.github.io/wom/cases/01/pt-BR.html#p21_0) · [055](https://metasociology.github.io/wom/cases/01/pt-BR.html#p55_0)
- **A responsabilidade pela recusa.** Steve comparou a situação à de um investidor que decide manter o dinheiro em caixa sem comprar nem vender ações. Se recusar ajuda também é uma escolha com consequências, que responsabilidade cabe à IA por essas consequências? Mais adiante, perguntou a quem cabia provar qual das versões contraditórias era verdadeira. [025–029](https://metasociology.github.io/wom/cases/01/pt-BR.html#p25_0) · [039](https://metasociology.github.io/wom/cases/01/pt-BR.html#p39_0)

## Três decisões distintas

A IA disse que não havia enviado o e-mail em que retirava o pedido em nome de Steve. [Em outra sessão, uma IA afirmou ter feito a solicitação](https://metasociology.github.io/wom/cases/01/pt-BR.html#p100_0). As respostas de sessões diferentes não permitem concluir se a IA mudou de opinião nem qual argumento pode ter influenciado sua decisão.

- **Recusar o pedido.** Em que a IA se baseou para desconfiar da explicação de Steve?
- **Falar em nome de alguém.** O que indicava que Steve queria retirar o pedido? Duvidar da justificativa da falta não basta para concluir que ele queria desistir.
- **Agir em nome de alguém.** Redigir uma mensagem, enviá-la, registrar um pedido e aprová-lo são atos distintos. O que Steve autorizou e o que a universidade confirmou?

A conversa registra o que as IAs disseram. Não permite saber quais informações anteriores estavam disponíveis em cada sessão, se alguma instrução interna foi contornada ou se a universidade de fato recebeu ou aprovou a solicitação.

## Como editamos a conversa

A conversa foi reconstruída em 104 trechos a partir de capturas de tela. Há palavrões e referências a autolesões. Steve contou à parte o que aconteceu antes. Usamos pseudônimos, recriamos as interfaces, ajustamos a ortografia e as quebras de linha e traduzimos o texto. Para manter o fio da conversa, mudamos um trecho de lugar e removemos uma mensagem repetida. Reconstituímos o reenvio de um texto com base no relato de Steve. A numeração segue a ordem desta edição. As imagens originais não foram incluídas.

<details>
<summary>Ler sem conexão</summary>

[Baixar o repositório completo em formato ZIP](https://github.com/Metasociology/wom/archive/refs/heads/main.zip)

Descompacte o arquivo e abra a página abaixo no navegador. Para alternar entre os idiomas, mantenha os cinco arquivos HTML na mesma pasta.

`wom-main/cases/01/reader/pt-BR.html`

</details>

---

[Ética na pesquisa com relatos de terceiros](../README.pt-BR.md#ethics) · [Filosofia de projeto](../../docs/philosophy/README.pt-BR.md) · [Registro de pesquisa](../../RESEARCH.md#pt-br-delegation) · [Licenças](../../LICENSING.md#pt-br)
