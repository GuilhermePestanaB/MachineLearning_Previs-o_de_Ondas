# Machine Learning para previsão de ondas

**Guilherme Pestana — MADOF/ASTOC 2026, PPG-DOT/UFF**  
Projeto acadêmico de Métodos de Análise de Dados em Oceanografia, sob orientação didática do professor André L. Belém.

> **Estado:** desenvolvimento, anterior à auditoria final. Os notebooks históricos não constituem ainda a versão consolidada nem um sistema de alerta operacional. Não utilizar para navegação ou decisões de segurança.

## Objetivo

Investigar reconstrução de lacunas, previsão direta da altura significativa espectral das ondas (HM0) e classificação probabilística de excedências na boia RJ-4 (SiMCosta/FURG), com variáveis ambientais e observações auxiliares. O estudo principal abrange março de 2024 a fevereiro de 2026, em grade de 30 minutos, com separação cronológica entre treino, validação e teste. Os horizontes são 1, 3, 6, 12 e 24 horas. O limiar experimental de 2,5 m refere-se à boia, não a um aviso oficial de ressaca.

## Código histórico

As versões abaixo preservam o código e o Markdown das etapas desenvolvidas, sem saídas de execução, dados incorporados ou checkpoints. A etapa 01 é diagnóstica; a 02 é a aquisição comparativa de referência.

| Etapa | Notebook |
|---|---|
| 01 | [Diagnóstico inicial](notebooks/desenvolvimento/01_Diagnostico_API.ipynb) |
| 02 | [Diagnóstico comparativo](notebooks/desenvolvimento/02_Diagnostico_Comparativo_Boias.ipynb) |
| 03 | [Análise oceanográfica ajustada](notebooks/desenvolvimento/03_Analise_Oceanografica_Ajustado.ipynb) |
| 04 | [Reconstrução de lacunas](notebooks/desenvolvimento/04_Reconstrucao_Lacunas.ipynb) |
| 05 | [Previsão A/B com checkpoints](notebooks/desenvolvimento/05_Previsao_Ondas_Checkpoints.ipynb) |
| 06 | [Classificação A/B com checkpoints](notebooks/desenvolvimento/06_Sistema_Alerta_AB_Checkpoints.ipynb) |
| 07 | [Sensibilidade e validação temporal](notebooks/desenvolvimento/07_Sensibilidade_Validacao_Temporal.ipynb) |

A = entradas observadas; B = entradas observadas e reconstruídas cronologicamente. Os alvos usados na avaliação permanecem observados. A execução retrospectiva da classificação foi concluída, mas não sustentou limiares de emissão validados. A análise de sensibilidade (P95 do ajuste e múltiplos blocos) foi executada em 50 rodadas reais com regressão logística. O P95 possibilitou calibração e seleção de limiar em 19 de 25 rodadas; o limiar de 2,5 m não atendeu aos critérios em nenhuma. O desempenho e os falsos alarmes ainda devem ser auditados; não há validação operacional. A auditoria integral e o notebook único permanecem pendentes.

## Execução provisória

1. Clone este repositório e crie um ambiente Python isolado:
   ```bash
   git clone https://github.com/GuilhermePestanaB/MachineLearning_Previs-o_de_Ondas.git
   cd MachineLearning_Previs-o_de_Ondas
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # Linux/macOS: source .venv/bin/activate
   python -m pip install -r requirements.txt
   jupyter lab
   ```
2. Consulte [data/README.md](data/README.md) para acesso autorizado aos dados e verificação do snapshot. Os ZIPs não são distribuídos neste repositório.
3. Execute os notebooks históricos 01–07 em ordem, com a pasta de trabalho contendo os ZIPs de entrada (normalmente a pasta do notebook no Jupyter, ou /content no Colab). O diagnóstico 02 pode ser dispensado se o snapshot autorizado já estiver disponível. Verifique nomes, hashes e manifestos.
4. O 04 gera o ZIP de reconstrução; 05 e 06 usam a aquisição e a reconstrução. O 06 treina classificadores próprios, sem precisar dos regressores do 05. O 07 usa os mesmos ZIPs de entrada e treina classificadores próprios; o ZIP de alerta anterior é opcional. Preserve checkpoints locais ou no Drive. No Colab, 05/06 podem solicitar montagem do Drive.
5. Execute `python tests/check_notebooks.py` a partir da raiz para verificar estrutura e ausência de outputs. Esse teste não valida os resultados científicos.

O arquivo de dependências é preliminar, não um lockfile de ambiente validado. O teste integral em ambiente limpo, as versões fixadas e a comparação quantitativa com resultados arquivados fazem parte da auditoria.

## Reprodutibilidade e próximos passos

- [Dados e proveniência](data/README.md)
- [Checksums dos snapshots privados](config/checksums_sha256.txt)
- [Resultados e regeneração](results/README.md)
- [Plano de auditoria](docs/auditoria.md)

A versão final terá um único notebook científico auditado, com aquisição ou leitura de snapshot autorizado, métodos, métricas e exportação. Não se deve confundir publicação de código com demonstração de reprodutibilidade completa.

## Créditos e condições de uso

Fonte dos dados: [SiMCosta/FURG](https://simcosta.furg.br/). Referência didática: [André L. Belém, pythonverse](https://github.com/andrebelem/pythonverse). Não redistribuir dados, derivados ou materiais didáticos sem autorização aplicável. A licença do código próprio será definida pelo autor antes da versão final; a presença pública do código não equivale a licença aberta de redistribuição.
