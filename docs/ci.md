# wom · CI

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português do Brasil](#pt-br)

[public.yml](../.github/workflows/public.yml) · [verify_public.py](../tools/verify_public.py)

<a name="ko"></a>

## 한국어 · 공개 자료 재현 검사

저장소 루트에서 Python 3.12와 표준 라이브러리의 SQLite, Node.js로 실행한다. 추가 패키지는 필요 없다.

```sh
python -X utf8 -B tools/verify_public.py all
```

`metadata`는 소스 구문, 다섯 언어의 문서 구성과 내부 링크, 예제 색인과 연구별 결과 위치, 파일 지문을 검사한다. `examples`는 예제 02·03·04를 실행하고 04의 기본·전체 계산, 항목 대조와 저장된 보고서를 확인한다. `studies`는 연구 04–06의 Python·SQLite·JavaScript 비교를 실행하고 31·34·49·67–75의 전체 출력과 저장값을 대조한다. 또한 [반올림 연구](../studies/rounding/README.md)의 Python·SQLite 계산을 대조한다. `--native`로 R과 Julia를 직접 실행하는 검사는 별도다.

공개 저장소의 `main`으로 보내는 PR과 `main` 푸시가 대상이다. 검사 실패 시 종료 코드는 0이 아니다. 생략·취소된 실행으로는 재현을 확인할 수 없다. 일부 표의 숫자를 대조한다. 번역 의미, 외부 출처, 실제 조사 결과의 타당성은 별도 검토가 필요하다.

[OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`](../RESEARCH.md#ko)

구현 담당이 검사와 다섯 언어 안내를 작성하고 정상·오류 사례를 자체 검사했다. 같은 설정의 별도 검토자 범위는 이 변경분이다. 사람 감수와 사용자 평가는 없었다.

<a name="en"></a>

## English · Reproducing the public examples and studies

Run from the repository root with Python 3.12, SQLite from the standard library and Node.js. No extra packages are needed.

```sh
python -X utf8 -B tools/verify_public.py all
```

`metadata` checks source syntax, document structure and local links across five languages, example indexes, study result paths and file hashes. `examples` runs examples 02, 03 and 04, including the core and full calculations for 04, field comparisons and a check against the saved report. `studies` runs the Python, SQLite and JavaScript comparison in studies 04–06 and compares the full output of 31, 34, 49 and 67–75 with the saved results. It also checks the Python and SQLite results in the [rounding study](../studies/rounding/README.en.md). Direct R and Julia execution with `--native` is separate.

Checks run on pull requests targeting `main` and pushes to `main` in the public repository. Failures exit with a nonzero status. Skipped or cancelled runs cannot confirm reproduction. The checks compare numbers in selected tables. Translation accuracy, external sources and the validity of real survey results need separate review.

[OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`](../RESEARCH.md#en)

The implementer wrote the checks and the five language editions and tested valid and faulty cases. A separate reviewer with the same settings covers this change. There was no human review or user evaluation.

<a name="ja"></a>

## 日本語 · 公開資料の再現性の確認

リポジトリのルートで Python 3.12、標準ライブラリの SQLite と Node.js を使って実行する。追加パッケージは不要である。

```sh
python -X utf8 -B tools/verify_public.py all
```

`metadata` はソースの構文、各言語版の文書構成と内部リンク、事例の索引、研究結果の参照先とファイルのハッシュ値を検査する。`examples` は事例 02・03・04 を実行し、04 の基本計算と全計算、項目別の比較、保存した報告との照合を行う。`studies` は研究 04–06 で Python・SQLite・JavaScript を比較し、31・34・49・67–75 の出力全体を保存した結果と照合する。 [丸めの研究](../studies/rounding/README.ja.md)の Python と SQLite の計算も照合する。`--native` による R と Julia の直接実行は別の検査である。

公開リポジトリの `main` 宛てのプルリクエストと `main` へのプッシュが対象である。検査に失敗すると終了コードは 0 以外になる。スキップや中止の場合、再現は確認できない。一部の表の数値を照合する。翻訳の意味、外部資料、実際の調査結果の妥当性は別途確認する必要がある。

[OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`](../RESEARCH.md#ja)

実装担当が検査と各言語版の説明を作成し、正常例と異常例を自己検査した。設定が同じ別の検証担当の対象は今回の変更である。人による監修と利用者評価は行っていない。

<a name="es"></a>

## Español · Reproducción de los ejemplos y estudios públicos

Ejecute el comando desde la raíz del repositorio con Python 3.12, SQLite de la biblioteca estándar y Node.js. No se requieren paquetes adicionales.

```sh
python -X utf8 -B tools/verify_public.py all
```

`metadata` comprueba la sintaxis del código, la estructura y los enlaces internos de las cinco versiones, los índices de ejemplos, las rutas de los resultados y las sumas de comprobación. `examples` ejecuta los ejemplos 02, 03 y 04, incluidos los cálculos básicos y completos de 04, la comparación por campos y el cotejo con el informe guardado. `studies` compara Python, SQLite y JavaScript en los estudios 04–06 y coteja toda la salida de 31, 34, 49 y 67–75 con los resultados guardados. También se comprueban los resultados de Python y SQLite del [estudio sobre redondeo](../studies/rounding/README.es.md). La ejecución directa de R y Julia con `--native` es independiente de la comprobación automática.

Se ejecuta en las solicitudes de incorporación dirigidas a `main` y en los envíos a `main` del repositorio público. Los fallos dan un código de salida distinto de 0. Las ejecuciones omitidas o canceladas no confirman la reproducción. Se cotejan cifras en algunas tablas. La fidelidad de las traducciones, las fuentes externas y la validez de resultados de encuestas reales requieren otra revisión.

[OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`](../RESEARCH.md#es)

La sesión de implementación preparó las comprobaciones y las cinco versiones lingüísticas y ensayó casos válidos y erróneos. Otra sesión con la misma configuración revisa este cambio. No hubo revisión humana ni evaluación con usuarios.

<a name="pt-br"></a>

## Português do Brasil · Reprodução dos exemplos e estudos públicos

Execute o comando na raiz do repositório com Python 3.12, SQLite da biblioteca padrão e Node.js. Não é preciso instalar pacotes adicionais.

```sh
python -X utf8 -B tools/verify_public.py all
```

`metadata` verifica a sintaxe do código, a estrutura e os links internos das cinco versões, os índices de exemplos, os caminhos dos resultados e as somas de verificação. `examples` executa os exemplos 02, 03 e 04, incluindo os cálculos básicos e completos de 04, a comparação por campo e a conferência com o relatório salvo. `studies` compara Python, SQLite e JavaScript nos estudos 04–06 e confere a saída completa de 31, 34, 49 e 67–75 com os resultados salvos. Também são conferidos os resultados em Python e SQLite do [estudo de arredondamento](../studies/rounding/README.pt-BR.md). A execução direta de R e Julia com `--native` é uma verificação separada.

As verificações são executadas nas solicitações de integração destinadas à `main` e nos envios à `main` do repositório público. Falhas geram um código de saída diferente de 0. Execuções ignoradas ou canceladas não confirmam a reprodução. São comparados os números de algumas tabelas. A fidelidade das traduções, as fontes externas e a validade dos resultados de pesquisas reais exigem análise separada.

[OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`](../RESEARCH.md#pt-br)

A sessão de implementação preparou as verificações e as cinco versões linguísticas e testou casos válidos e incorretos. Outra sessão com a mesma configuração revisa esta alteração. Não houve revisão humana nem avaliação com usuários.
