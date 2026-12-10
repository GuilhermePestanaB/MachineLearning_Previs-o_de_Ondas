# Dados de entrada e proveniência

Fonte: SiMCosta/FURG — https://simcosta.furg.br/. O código de aquisição está no notebook consolidado e, historicamente, no notebook 02, com parâmetros, datas, cache e logs. O acesso por API não implica autorização de redistribuição. O conjunto original e produtos derivados permanecem em armazenamento privado até confirmação dos termos e permissões. Não copiar dados ou checkpoints para o repositório público.

| Estação | ID | API | Papel |
|---|---:|---|---|
| RJ-4 | 12 | metereo_data, oceanic_data, perfil_correntes | alvo HM0 e variáveis locais |
| RJ-3 | 3 | mesmas rotas | comparação histórica |
| CDRJ-1 | 518 | intrans_data | ondas auxiliares e partições sea/swell |
| DHN-304 | 304 | intrans_data | nível relativo ao zero instrumental |

Aquisição comparativa: 2023 a dezembro de 2026, com intervalos específicos de cada estação no notebook 02. Janela de estudo: 01/03/2024 a 01/03/2026 (fim exclusivo para início do bin, horário de Brasília). Grade de 30 minutos; 35.040 bins potenciais. A grade usa horário de Brasília com armazenamento temporal UTC; metadados e latência operacional exigem confirmação.

## Reprodução com dados autorizados

- Solicitar acesso autorizado ao snapshot `diagnostico_comparativo_simcosta.zip` congelado, sem recompactar. Verificar SHA-256 em [config/checksums_sha256.txt](../config/checksums_sha256.txt).
- Usar o snapshot no notebook [consolidado](../notebooks/MADOF_ML_Final_Consolidado_V2.ipynb), conforme [instruções de reprodução](../docs/reprodutibilidade.md). Não são necessários os ZIPs intermediários históricos para treinar do zero.
- Reaquisição via API é possível pelo código, sujeita a condições de acesso e alterações dos dados. Não equivale automaticamente à reprodução do snapshot original. Não inserir credenciais no notebook ou GitHub.
- Para verificar SHA-256: PowerShell `Get-FileHash arquivo.zip -Algorithm SHA256` ou Linux/macOS `shasum -a 256 arquivo.zip`.

O holdout retrospectivo adicional compreende março a dezembro de 2026. Nenhum dado, modelo ou produto derivado é distribuído aqui.
