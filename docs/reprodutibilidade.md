# Reprodução e verificação dos resultados

## Ambiente

Python 3.13.18, dependências científicas diretas em requirements.txt. As versões transitivas e a configuração de BLAS/SO não estão integralmente bloqueadas. O snapshot autorizado tem SHA-256 registrado em config/checksums_sha256.txt. Não recompactar nem substituir silenciosamente. O acesso à API dinâmica pode mudar a série; eventual autenticação futura precisa ser confirmada com o provedor.

## Passos

1. Abra o notebook consolidado em kernel novo. No Colab mantenha USAR_DRIVE=True; localmente use False. Disponibilize o snapshot no caminho SNAPSHOT.
2. Para executar sem dados reais, MODO='sintetico' usa dados artificiais e não produz evidência científica. Para verificar resultados arquivados, MODO='resultados' lê quatro ZIPs em PASTA_ARQUIVOS ou diretórios históricos; não treina.
3. Para reproduzir: MODO='completo', FONTE='snapshot', USAR_CHECKPOINTS=True, FORCAR_RETREINO=True, DIRETORIO_REPRODUCAO com nome novo, EXECUTAR_HOLDOUT=False, HASH_PROTOCOLO_APROVADO='' e HASH_V2_APROVADO=''. Mantenha parâmetros científicos. Execute o desenvolvimento. O código recusa sobrescrever congelamentos.
4. Se a sessão cair, retome com FORCAR_RETREINO=False no mesmo diretório, desde que os checkpoints sejam próprios e íntegros. Não carregue joblib de terceiros.
5. Confira o desenvolvimento e copie os hashes V1 e V2 impressos para os campos de aprovação. Reinicie o kernel; mantenha diretório e FORCAR_RETREINO=False, EXECUTAR_HOLDOUT=True. Execute tudo. Preserve os quatro ZIPs e o notebook com outputs privadamente.
6. Compare manifestos, conteúdo e métricas com a referência histórica. Um novo ZIP pode ter hash diferente por timestamps ou proveniência; investigue diferenças científicas. Não ajuste parâmetros para obter concordância.

## Verificação realizada — 09/12/2026

Último notebook executado: 34 células (uma vazia adicional); 18 células de código incluindo a vazia; nenhum output de erro. Logs: ambiente histórico, snapshot esperado, testes V1 e V2 aprovados; desenvolvimento congelado recuperado no diretório de reprodução; avaliação holdout V1 e V2 concluída; verificação integrada dos manifestos.

| ZIP | Checksums internos verificados | Arquivos internos idênticos ao histórico |
|---|---:|---:|
| Desenvolvimento V1 | 46 | 47/47 |
| Holdout V1 | 39 | 38/40 |
| Desenvolvimento V2 | 19 | 19/20 |
| Holdout V2 | 17 | 17/18 |
| Total | 121 | 121/125 |

Diferenças: manifesto_final.json e protocolo_congelado.csv no holdout V1; manifesto_v2.json nos dois ZIPs V2. Séries temporais, tabelas de métricas e figuras exportadas idênticas byte a byte. Os hashes externos da reprodução estão em config/checksums_sha256.txt. O hash V1 coincide com o histórico; V2 incorpora checksums dos artefatos pais e portanto mudou. Os logs finais confirmam recuperação dos modelos de reprodução, não um novo treinamento completo nessa última execução. A comparação valida os artefatos exportados; não recalcula todas as métricas dos Parquet ou inspeciona modelos binários, nem constitui replicação independente por outra equipe.

## Leitura dos resultados

V1 fornece diagnóstico, reconstrução, previsão e contrafactual. V2 substitui tabelas correspondentes de classificação e episódios; não altera as probabilidades brutas. A revisão ocorreu após o exame inicial do holdout: não descrever como validação prospectiva ou novo teste independente. Nenhum limiar operacional validado. A publicação de dados/derivados permanece condicionada à autorização aplicável.
