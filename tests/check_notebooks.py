"""Verificação estrutural dos notebooks históricos; não executa modelos nem acessa dados."""
from pathlib import Path
import json

import nbformat

root = Path(__file__).resolve().parents[1]
folder = root / "notebooks" / "desenvolvimento"
expected = {
    "01_Diagnostico_API.ipynb": 9,
    "02_Diagnostico_Comparativo_Boias.ipynb": 17,
    "03_Analise_Oceanografica_Ajustado.ipynb": 27,
    "04_Reconstrucao_Lacunas.ipynb": 26,
    "05_Previsao_Ondas_Checkpoints.ipynb": 22,
    "06_Sistema_Alerta_AB_Checkpoints.ipynb": 44,
    "07_Sensibilidade_Validacao_Temporal.ipynb": 23,
}
for name, count in expected.items():
    path = folder / name
    raw = json.loads(path.read_text(encoding="utf-8"))
    nb = nbformat.read(str(path), as_version=4)
    nbformat.validate(nb)
    assert len(raw["cells"]) == count, name
    for cell in raw["cells"]:
        assert not cell.get("attachments"), name
        if cell["cell_type"] == "code":
            assert cell.get("outputs") == [], name
            assert cell.get("execution_count") is None, name
    print(f"OK: {name} ({count} células)")
print("Verificação estrutural concluída. Nenhuma análise científica foi executada.")
