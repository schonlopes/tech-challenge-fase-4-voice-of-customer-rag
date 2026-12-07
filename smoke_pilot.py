"""Run two live checks without exporting review text."""
import json
from pathlib import Path
from rag import answer, retrieve

index = json.loads(Path("artifacts/index-pilot.json").read_text(encoding="utf-8"))
question = "O que clientes insatisfeitos relatam sobre atraso na entrega?"
evidence = retrieve(index, question, top_k=6, threshold=0.55, max_score=2)
assert evidence and all(doc["score"] <= 2 for doc in evidence)
result = answer(question, evidence, "qwen2.5:3b")
print(json.dumps({
    "documents": len(index["documents"]),
    "retrieved": len(evidence),
    "similarities": [doc["similarity"] for doc in evidence],
    "status": result["status"],
    "claims": len(result["claims"]),
    "sources": len(result["evidence"]),
}, ensure_ascii=False))
assert result["status"] == "answered", "O piloto não produziu resposta citada."

unrelated = "Qual é a órbita de Netuno?"
evidence = retrieve(index, unrelated, top_k=6, threshold=0.55)
result = answer(unrelated, evidence, "qwen2.5:3b")
print(json.dumps({"out_of_scope_retrieved": len(evidence), "status": result["status"]}))
assert result["status"] == "insufficient_evidence"
