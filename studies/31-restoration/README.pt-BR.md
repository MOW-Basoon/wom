# 31 · O que se recupera ao reincluir uma versão?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Apagar o número de uma versão do registro inicial durante uma exclusão temporária pode impedir que se determine se ela atendia aos critérios originais. Neste exemplo, manter o registro inicial separado da exclusão vigente permite saber se resta alguma versão elegível.

Um artigo fictício tem de 1 a 4 versões. Uma versão deve ter um resumo convencional, conter a expressão procurada e ter sido divulgada até o momento do recebimento do artigo, inclusive. Para cada versão há 8 combinações das três condições. Em cada um dos 4680 catálogos, registram-se no máximo os dois primeiros números elegíveis em ordem crescente. Os identificadores são fixos e os avisos são confiáveis e chegam em ordem.

Compare um catálogo em que nenhuma das duas versões atende aos critérios com outro em que apenas a primeira atende. Se o número registrado for apagado ao excluir a primeira versão, os dois registros ficam vazios. Após a reinclusão, o primeiro catálogo não tem versão elegível e o segundo tem uma. O aviso de reinclusão apenas suspende a exclusão e não comprova a elegibilidade inicial.

| Etapa | Sobrescrita · grupos ambíguos | Sobrescrita · históricos nesses grupos | Preservação · grupos ambíguos | Preservação · históricos nesses grupos |
|---|---:|---:|---:|---:|
| 31.1 · Excluir uma versão | 0/45 | 0/18056 | 0/75 | 0/18056 |
| 31.2 · Reincluí-la | 10/45 | 12272/18056 | 0/75 | 0/18056 |
| 31.3 · Excluir outra versão | 20/62 | 40508/52352 | 0/182 | 0/52352 |

O numerador conta os grupos em que o mesmo registro recebido é compatível tanto com a presença quanto com a ausência de uma versão elegível, ou os históricos desses grupos. O denominador conta todos os grupos ou históricos da etapa e do método. A última etapa inclui a escolha de outra versão a excluir. As frações não estimam taxas reais de erro.

Apenas uma exclusão é permitida por vez, portanto não se podem perder os dois números iniciais ao mesmo tempo. Se apenas um foi registrado, era o único elegível. O registro preservado permite determinar se resta alguma versão elegível e indicar uma delas. Não foram verificados o total exato restante, exclusões simultâneas, avisos fora de ordem nem o armazenamento mínimo com reinclusão. As ferramentas existentes resolvem o exemplo. A necessidade de uma linguagem independente continua em aberto.

Execute com Python 3.12 na raiz do repositório. Python enumera os catálogos e SQLite gera os mesmos catálogos separadamente e os agrupa. Antes de exibir o resultado, check.py compara toda a saída calculada com results.json. São aceitas as quebras de linha LF e CRLF. Se houver qualquer outra diferença, o programa termina com o código 1 sem exibir o resultado. Para cada etapa, claims.json aponta para duas linhas na ordem de sobrescrita e preservação.

```sh
python -X utf8 -B studies/31-restoration/check.py
```

[check.py](check.py) · [restore.sql](restore.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Exclusão e reinclusão de versões. Estudo 31, revisão 2. Dados sintéticos e código originais deste repositório. Ao citar, indique o commit utilizado.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo projeto preparou os dados sintéticos, a implementação, as traduções e as verificações próprias. Outro revisor com a mesma configuração verificou a revisão do estudo. A integração dos arquivos para publicação e as traduções completas têm escopo de revisão separado. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor apontou a premissa da reinclusão em uma versão anterior e recalculou as seis linhas da revisão. A integração e as traduções completas vieram depois dessa análise, que não constitui autorização para publicar.

[Início](../../README.pt-BR.md) · [RESEARCH](../../RESEARCH.md#pt-br) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#pt-br)
