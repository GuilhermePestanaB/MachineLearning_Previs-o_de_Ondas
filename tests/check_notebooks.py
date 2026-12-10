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
# Notebook de referência; o código embutido V2 é texto Python verificável.
import ast
import hashlib
final = root / "notebooks/MADOF_ML_Final_Consolidado_V2.ipynb"
raw = json.loads(final.read_text(encoding="utf-8"))
nbformat.validate(nbformat.read(str(final), as_version=4))
assert len(raw["cells"]) == 33
code = [c for c in raw["cells"] if c["cell_type"] == "code"]
assert len(code) == 17
for cell in raw["cells"]:
    assert not cell.get("attachments")
for cell in code:
    assert cell["outputs"] == [] and cell["execution_count"] is None
    ast.parse("".join(cell["source"]))
config = "".join(raw["cells"][2]["source"])
assert "MODO='resultados'" in config
assert "EXECUTAR_HOLDOUT=False" in config
assert "HASH_PROTOCOLO_APROVADO=''" in config
assert "HASH_V2_APROVADO=''" in config
src = next("".join(c["source"]) for c in code if "_V2_FONTE_ORIGINAL = " in "".join(c["source"]))
assignment = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "_V2_FONTE_ORIGINAL")
def literal_string(node):
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return literal_string(node.left) + literal_string(node.right)
    return ast.literal_eval(node)
embedded = literal_string(assignment.value)
assert hashlib.sha256(embedded.encode("utf-8")).hexdigest() == "26b718f12378dfa882c076bde6bd31734587767bf96cf5d742b9f294b3f30eb3"
ast.parse(embedded)
print("OK: notebook consolidado V2 (33 células; fonte V2 íntegra)")
print("Verificação estrutural concluída. Nenhuma análise científica foi executada.")
