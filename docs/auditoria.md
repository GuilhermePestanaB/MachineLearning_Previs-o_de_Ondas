# Plano de auditoria científica e computacional

**Estado: pendente.** Este documento é um plano, não certificação dos resultados. Os sete notebooks históricos foram preservados sem outputs e não foram recalculados nesta publicação.

- [ ] Validar endpoints, campos, unidades, convenções direcionais, UTC, localização e latência das estações.
- [ ] Conferir grade, agregação vetorial/circular, QC, flags, cobertura e lacunas. Harmonizar o pré-processamento repetido.
- [ ] Verificar causalidade das entradas, fronteiras de partições, ajustes de normalização, seleção de modelos e reconstrução cronológica.
- [ ] Verificar ACF/CCF, sinais, projeção costeira, Fourier, wavelets, máscaras e interpretação.
- [ ] Auditar reconstrução, seleção de lacunas artificiais, extremos, erro por fonte e preservação dos alvos observados.
- [ ] Auditar previsão, persistência, suporte comum A/B, origens adicionais, erros extremos e incerteza por blocos.
- [ ] Auditar classificação: rótulos futuros conhecidos, prevalência, Brier/AP, calibração, limiar, falsos alarmes, censura, início dos eventos e monotonicidade por horizonte.
- [x] Executar sensibilidade com P95 calculado somente no ajuste e validação temporal em múltiplos blocos (07, 50 rodadas reais).
- [ ] Auditar a sensibilidade: suporte amostral, referência de altura atual, pooling de blocos com limiares P95 distintos, custo e falsos alarmes; não escolher critérios em função do teste já examinado.
- [ ] Registrar achados, severidade, evidência, correções, impacto e resultados alterados.
- [ ] Construir um único notebook reprodutível, com Markdown explicativo, funções únicas, parâmetros centralizados, checkpoints opcionais e modo sintético separado.
- [ ] Fixar ambiente, seeds e hashes; executar a partir de clone limpo com snapshot autorizado; comparar métricas com tolerâncias explícitas.
- [ ] Verificar licença do código, permissão de publicação de dados e derivados, créditos e documentação final.

O teste retrospectivo não equivale a teste prospectivo independente. O protótipo não é um alerta oficial. Resultados negativos e limitações devem ser preservados. Não retreinar etapas caras desnecessariamente, mas invalidar checkpoints quando houver alteração incompatível no código, dados ou ambiente.
