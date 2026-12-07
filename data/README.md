# Dados de entrada e proveniência

Fonte: SiMCosta/FURG — https://simcosta.furg.br/. O código de aquisição está no notebook 02, com parâmetros, datas, cache e logs. O acesso por API não implica autorização de redistribuição. O conjunto original e produtos derivados permanecem em armazenamento privado até confirmação dos termos e permissões. Não copiar dados ou checkpoints para o repositório público.

| Estação | ID | API | Papel |
|---|---:|---|---|
| RJ-4 | 12 | metereo_data, oceanic_data, perfil_correntes | alvo HM0 e variáveis locais |
| RJ-3 | 3 | mesmas rotas | comparação histórica |
| CDRJ-1 | 518 | intrans_data | ondas auxiliares e partições sea/swell |
| DHN-304 | 304 | intrans_data | nível relativo ao zero instrumental |

Aquisição comparativa: 2023 a dezembro de 2026, com intervalos específicos de cada estação no notebook 02. Janela de estudo: 01/03/2024 a 01/03/2026 (fim exclusivo para início do bin, horário de Brasília). Grade de 30 minutos; 35.040 bins potenciais. As convenções instrumentais, fuso, unidades e latência deverão ser confirmadas na auditoria.

## Reprodução com dados autorizados

- Obter acesso autorizado à mesma versão de dados ou ao snapshot congelado privado. Consultar o autor e as condições SiMCosta/FURG.
- Manter o arquivo `diagnostico_comparativo_simcosta.zip` sem recompactar. Ele contém as séries harmonizadas, contagens, cobertura e manifesto. Verificar seu SHA-256 antes do uso.
- A alternativa de reaquisição executa o notebook 02 com modo completo, gera a pasta `diagnostico_comparativo_simcosta/` e permite empacotá-la, a partir do diretório de trabalho:
  ```python
  import shutil
  shutil.make_archive("diagnostico_comparativo_simcosta", "zip", "diagnostico_comparativo_simcosta")
  ```
  A API dinâmica pode devolver uma versão diferente; um ZIP recompactado também pode ter hash diferente. Registrar a divergência, não forçar aceitação de um snapshot incompatível.
- Colocar o ZIP autorizado na pasta de trabalho do notebook 03/04/05/06. O notebook 04 gera `reconstrucao_simcosta.zip`, necessário para o cenário B.
- Verificar hashes em [config/checksums_sha256.txt](../config/checksums_sha256.txt). Exemplo local: use PowerShell `Get-FileHash arquivo.zip -Algorithm SHA256` ou Linux/macOS `shasum -a 256 arquivo.zip`.

Os ZIPs de previsão e alerta são resultados, não entradas necessárias para treinar o classificador. Nenhum dado real foi incluído nesta publicação inicial.
