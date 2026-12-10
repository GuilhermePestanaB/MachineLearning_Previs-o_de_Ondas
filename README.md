# Machine Learning para previsão de ondas

**Guilherme Pestana — MADOF/ASTOC 2026, PPG-DOT/UFF**  
Projeto acadêmico de Métodos de Análise de Dados em Oceanografia, sob orientação didática do professor André L. Belém.

> **Estado: versão consolidada V2, com verificação de reprodução dos resultados arquivados.** Projeto de artigo em preparação; não é alerta operacional nem produto para navegação ou decisões de segurança.

## Notebook de referência

[**MADOF_ML_Final_Consolidado_V2.ipynb**](notebooks/MADOF_ML_Final_Consolidado_V2.ipynb) — código integral, documentação, testes, reconstrução, previsão, classificação, revisão dos episódios e exportação. Não requer os sete notebooks históricos nem o script externo da revisão.

## Objetivo e desenho

Investigar a reconstrução de lacunas e a previsão direta de HM0 na RJ-4 (SiMCosta/FURG) com entradas observadas (A) ou observadas e reconstruídas cronologicamente (B). A avaliação usa somente alvos observados. Grade de 30 minutos; horizontes 1, 3, 6, 12 e 24 h. Desenvolvimento de março de 2024 a fevereiro de 2026; teste temporal adicional de março a dezembro de 2026. O limiar experimental é 2,5 m, com P95 do ajuste como sensibilidade, não um aviso oficial de ressaca. A revisão V2 trata a censura de episódios por lacunas, sem retreinar classificadores. Não há validação de limiar de alerta.

## Como executar

1. Obtenha acesso autorizado ao snapshot descrito em [data/README.md](data/README.md).
2. Use Python 3.13.18 e as versões científicas registradas em [requirements.txt](requirements.txt). Crie um ambiente isolado; instale as dependências com `python -m pip install -r requirements.txt`. Abra o notebook no Jupyter ou Colab.
3. O padrão `MODO='resultados'` verifica os quatro ZIPs existentes. Sem esses arquivos, escolha `MODO='sintetico'` para um teste funcional, ou `MODO='completo'` para reproduzir com o snapshot autorizado.
4. Para reprodução do zero, use diretório novo, `FORCAR_RETREINO=True` e `EXECUTAR_HOLDOUT=False`. Após conferir os hashes V1 e V2 do desenvolvimento, execute a segunda passagem com `FORCAR_RETREINO=False`, `EXECUTAR_HOLDOUT=True` e os hashes aprovados. Não reutilize hashes de outra reprodução. Veja [instruções detalhadas](docs/reprodutibilidade.md).
5. `python tests/check_notebooks.py` verifica estrutura e ausência de outputs; não substitui os testes científicos internos.

## Documentação

- [Metodologia](docs/metodologia.md)
- [Auditoria e revisão V2](docs/auditoria.md)
- [Relatório e instruções de reprodutibilidade](docs/reprodutibilidade.md)
- [Hashes de referência](config/checksums_sha256.txt) e [protocolos](config/protocolos.md)
- [Dados](data/README.md) e [resultados](results/README.md)

## Histórico de desenvolvimento

Os sete notebooks em [notebooks/desenvolvimento/](notebooks/desenvolvimento/) permanecem preservados para rastreabilidade, mas foram superados pelo notebook consolidado. Não usar as conclusões preliminares sobre P95 e limiares como resultados finais.

| Etapa | Notebook |
|---|---|
| 01 | [Diagnóstico inicial](notebooks/desenvolvimento/01_Diagnostico_API.ipynb) |
| 02 | [Diagnóstico comparativo](notebooks/desenvolvimento/02_Diagnostico_Comparativo_Boias.ipynb) |
| 03 | [Análise oceanográfica ajustada](notebooks/desenvolvimento/03_Analise_Oceanografica_Ajustado.ipynb) |
| 04 | [Reconstrução de lacunas](notebooks/desenvolvimento/04_Reconstrucao_Lacunas.ipynb) |
| 05 | [Previsão A/B com checkpoints](notebooks/desenvolvimento/05_Previsao_Ondas_Checkpoints.ipynb) |
| 06 | [Classificação A/B com checkpoints](notebooks/desenvolvimento/06_Sistema_Alerta_AB_Checkpoints.ipynb) |
| 07 | [Sensibilidade e validação temporal](notebooks/desenvolvimento/07_Sensibilidade_Validacao_Temporal.ipynb) |

## Créditos e condições de uso

Fonte: [SiMCosta/FURG](https://simcosta.furg.br/). Referência didática: [André L. Belém, pythonverse](https://github.com/andrebelem/pythonverse). Este repositório publica código sem outputs, dados, modelos ou checkpoints. Confirmar autorização específica antes de redistribuir dados e derivados. Licença do código próprio a definir pelo autor; disponibilidade pública não equivale a licença aberta. A avaliação de 2026 é retrospectiva e a revisão V2 ocorreu após o primeiro exame do holdout; reprodução computacional não implica teste prospectivo independente.
