# 34 · É possível manter a decisão quando mudam as regras de correção?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Inverter a ordem permitida das correções pode gerar duas respostas para o mesmo registro. O estudo 34 compara quais registros podem ser transferidos para uma nova regra antes e logo depois da primeira correção.

## Dados simulados e decisão

Para uma versão fictícia de um artigo, registra-se, nesta ordem, se há resumo convencional (R), se há correspondência com a expressão procurada (P) e se a versão foi divulgada até o momento do recebimento do artigo (T). Inclui-se a divulgação simultânea. O valor falso é 0 e o verdadeiro é 1. Apenas 111 atende aos critérios. Há 8 estados. A primeira correção pode atribuir qualquer valor a qualquer campo, inclusive o valor atual. O primeiro campo restringe a segunda correção. A codificação das permissões a partir do bit menos significativo na ordem RR, RP, RT, PR, PP, PT, TR, TP, TT gera 512 tabelas. Por exemplo, PT permite corrigir T depois de P.

## 34.1 · Antes da primeira correção

Estados com a mesma decisão atual e as mesmas decisões posteriores permitidas pela tabela anterior recebem o mesmo código. A transferência é possível se cada código anterior determinar um único código novo. Conta-se um par de campos distintos se pelo menos uma ordem for permitida. Por exemplo, basta que se permita RP ou PR para contar o par R e P. É possível transferir todos os registros iniciais se e somente se a nova tabela não acrescentar nenhum par desse tipo. A direção continua relevante para autorizar cada correção.

Dos 261632 pares ordenados de tabelas distintas, 140096 atendem a essa condição. Destes, 120925 podem perder a garantia conforme o primeiro campo e o valor atribuído. A garantia se mantém após qualquer primeira correção em 19171 pares. Em separado, o Python identificou 31232 pares com códigos numéricos iniciais idênticos nessa numeração.

## 34.2 · Logo após a primeira correção

Mantêm-se apenas o primeiro campo e o valor atribuído, a decisão atual e todas as respostas seguintes permitidas pela tabela anterior. Descartam-se o estado e o código iniciais. Se o primeiro valor for 0, corrigir outro campo mantém a reprovação. Só se perde a garantia se passar a ser permitido corrigir o mesmo campo. Se o primeiro valor for 1, o resultado de voltar a corrigir esse campo já está determinado. Só se perde a garantia se passar a ser permitido corrigir outro campo antes proibido. A garantia vale para ambos os valores se e somente se a nova linha não acrescentar ações após esse primeiro campo.

Há 3 opções de primeiro campo × 8 linhas antigas × 8 linhas novas, num total de 192 linhas. Nenhum dos valores tem garantia em 21 linhas, apenas o valor 1 em 27, apenas o valor 0 em 63 e ambos em 81. Os bits de cada linha seguem a ordem R, P, T a partir do menos significativo.

## 34.3 · Contraexemplo com a ordem invertida

A tabela anterior 32 permite apenas PT e a nova 128 permite apenas TP. A transferência é possível antes da primeira correção. T1 atribui verdadeiro a T. Como a tabela anterior não permite outra ação, ambos os registros guardam apenas a reprovação. Ao aplicar P1 com a nova tabela, os resultados divergem.

| RPT inicial | Após T1 | Registro anterior | Após P1 | Decisão |
|---|---|---|---|---|
| 000 | 001 | 0 | 011 | 0 |
| 100 | 101 | 0 | 111 | 1 |

## Limites

Pressupõe-se que a versão, as duas tabelas e os dados sobre o campo corrigido e seu valor estejam corretos. Registros individuais podem ser transferidos mesmo quando a garantia geral falha. Não se avaliaram a recuperação de decisões passadas, a autorização real, históricos mais longos nem a utilidade para os usuários. As ferramentas existentes permitem calcular este modelo. A necessidade de uma linguagem independente continua sem comprovação.

## Reprodução

Execute na raiz do repositório com Python 3.12. O Python aplica as correções aos estados e o SQLite constrói separadamente os estados possíveis logo após a correção. Comparam-se as linhas e os totais de transições. Antes de exibir o resultado, check.py compara toda a saída calculada com results.json. São aceitas as quebras de linha LF e CRLF. Se houver qualquer outra diferença, o programa termina com o código 1 sem exibir o resultado. Os caminhos em claims.json indicam os resultados de cada seção.

```sh
python -X utf8 -B studies/34-transition/check.py
```

[machine.py](machine.py) · [transfer.py](transfer.py) · [check.py](check.py) · [step.sql](step.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Mudanças nas regras de correção e transferência de registros. Estudo 34, revisão 1. Dados simulados e código de autoria própria. Cite o commit utilizado.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo desenho do estudo criou os dados, implementou o experimento, traduziu os textos e realizou as verificações internas. Outro revisor com as mesmas configurações conferiu a revisão do estudo. A montagem dos arquivos para publicação e as traduções integrais são verificadas separadamente. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor apontou a importância do momento da primeira correção e recalculou as contagens de transições e as condições por valor atribuído. A montagem do código para publicação e as traduções integrais vieram depois. Essa revisão não autorizou a publicação.

[Início](../../README.pt-BR.md) · [RESEARCH](../../RESEARCH.md#pt-br) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#pt-br)
