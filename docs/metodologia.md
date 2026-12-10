# Metodologia consolidada

A referência normativa do experimento é o notebook [consolidado V2](../notebooks/MADOF_ML_Final_Consolidado_V2.ipynb). Este texto resume o desenho, sem substituir os parâmetros e funções do código.

## Questões científicas

1. Desempenho de reconstrução híbrida frente a persistência, interpolação retrospectiva e climatologia, em lacunas artificiais de durações distintas.
2. Contribuição incremental da estação auxiliar e do vento para previsão de HM0.
3. Efeito da disponibilidade de entradas reconstruídas sobre cobertura e precisão de previsão em suporte pareado.
4. Habilidade probabilística de antecipação de ondas altas e limites para calibração/decisão sob dados descontínuos.

## Desenho

- RJ-4 como alvo; CDRJ-1 como fonte auxiliar; dados meteorológicos e demais estações para diagnóstico. Grade de 30 min; janelas cronológicas e controle de qualidade.
- Ajuste, seleção, calibração, decisão e teste são separados. Desenvolvimento 01/03/2024–01/03/2026; teste adicional até dezembro de 2026. Dobras F1–F3 sobrepostas são sensibilidades temporais, não testes independentes.
- Reconstrução retrospectiva admite interpolação; reconstrução cronológica usa passado e idade da lacuna. A avaliação usa observações verdadeiras, não imputações como alvo.
- Modelos lineares/logísticos, Random Forest e MLP no pipeline principal; seleção com parcimônia. Previsões diretas em 1, 3, 6, 12 e 24 h; referências convencionais e comparações em suporte comum. A/B são sistemas treinados separadamente, não identificação causal do efeito isolado da imputação; contrafactual com modelos fixos complementa a comparação.
- Bootstrap temporal em blocos de 48, 96 e 168 h; 96 h como referência. Relatar cobertura e erro em separado, inclusive condições extremas.
- Classificação de excedência futura: 2,5 m principal experimental, P95 do ajuste exploratório. Rótulos incompletos tratados como indeterminados quando necessário; avaliação por Brier, AP e referências. Calibração e seleção de limiar condicionadas ao suporte de eventos; mínimo de oito eventos elegíveis, entre outras condições. Não interpretar ausência de limiar como ausência de risco.
- V2 distingue separações confirmadas e indeterminadas por falhas. Excedências candidatas não comprovam independência; lacunas não são calma. Mantém os modelos e verifica igualdade das estimativas brutas. Reavalia calibração e decisão nos blocos de desenvolvimento antes do holdout revisado.
- Fourier, wavelets e correlações suplementares são exploratórias, não entradas obrigatórias dos modelos.

## Limitações

Escassez de episódios independentes, erros em extremos, lacunas longas/simultâneas, dependência da estação auxiliar e latência real não validada operacionalmente. Revisão pós-holdout deve ser explicitada no artigo. A reprodução de resultados não elimina limitações de validade externa.
