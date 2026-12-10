# Auditoria científica e computacional — estado consolidado

A auditoria independente do projeto motivou o notebook único V1, com correções relativas a causalidade, partições, suporte amostral, comparação A/B, incerteza temporal, rótulos desconhecidos, calibração, decisão, referências e reprodutibilidade. O relatório integral privado não é redistribuído aqui.

| Tema | Tratamento no notebook final |
|---|---|
| Causalidade e fronteiras | Testes unitários, alvos observados, reconstrução cronológica distinta da retrospectiva |
| Reconstrução | Lacunas artificiais, referências convencionais, limites de suporte, análise por duração |
| Previsão | Suporte comum e cobertura separados; contrafactual de entradas com modelos fixos; bootstrap em blocos |
| Extremos | Rótulos completos/conhecidos, antecipação vs evento em curso, referências, monotonicidade, critérios de suficiência |
| Validação temporal | Partições cronológicas, P95 do ajuste, sensibilidades F1–F3, congelamento do desenvolvimento |
| Episódios | V1 agrupava excedências separadas por falhas; V2 distingue separação confirmada de indeterminada e não considera lacunas como calma |
| Reprodutibilidade | Snapshot e ambientes registrados, testes internos, manifestos SHA-256, comparação de quatro ZIPs históricos e reproduzidos |

## Sequência V1 → V2

A regra V1 exigia 24 h consecutivas observadas abaixo do limiar para separar episódios. Após examinar o holdout de 2026, identificou-se que lacunas podiam fundir excedências de meses diferentes. A revisão V2 acrescentou grupos candidatos e censura explícita, conservando a evidência necessária para contar eventos elegíveis. Calibração e decisão foram reavaliadas no desenvolvimento; estimativas brutas foram preservadas. Nenhum dos 50 experimentos de desenvolvimento sustentou calibração ou limiar aprovado. O holdout V2 é retrospectivo pós-correção, não um novo teste cego. Resultados preliminares do notebook 07 foram superados.

## Pendências e limites

A comparação dos arquivos reproduzidos não é revisão por pares nem certificação operacional. A última execução recuperou modelos já congelados no diretório de reprodução; o log final não contém todo o ajuste ocorrido antes da recuperação. Não foi efetuado recálculo independente de todas as métricas diretamente dos Parquet nem inspeção dos binários. Metadados instrumentais/latência e autorização específica de redistribuição ainda precisam ser confirmados. Não publicar dados, modelos, materiais didáticos ou derivados sem permissão aplicável.
