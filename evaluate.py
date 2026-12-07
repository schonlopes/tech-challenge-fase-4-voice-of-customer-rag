"""Calibrate a retrieval gate on development questions and score a separate set."""
import argparse
import json
from pathlib import Path

from rag import retrieve


DEV = [
    ("Que relatos mencionam atraso no prazo de entrega?", True),
    ("O que dizem sobre produtos quebrados na entrega?", True),
    ("Há elogios à embalagem dos produtos?", True),
    ("Qual é a composição química da atmosfera de Saturno?", False),
    ("Quem venceu a Copa do Mundo de 1930?", False),
    ("Qual foi a margem operacional auditada da Olist em 2017?", False),
]

TEST = [
    ("Algum cliente relata ter recebido um item diferente do pedido?", True),
    ("O que relatam sobre compras que chegaram antes do prazo?", True),
    ("O que os consumidores dizem sobre dificuldades para falar com o atendimento?", True),
    ("Como calcular a derivada de uma função quadrática?", False),
    ("Qual é a dose recomendada de vitamina D para adultos?", False),
    ("Qual foi o lucro líquido da Olist no último trimestre de 2018?", False),
]


def score(rows, threshold):
    return sum((row["max_similarity"] >= threshold) == row["expected_pass"] for row in rows)


def rank(index, questions):
    rows = []
    for question, expected in questions:
        hits = retrieve(index, question, top_k=5, threshold=-1)
        rows.append({
            "question": question,
            "expected_pass": expected,
            "max_similarity": hits[0]["similarity"],
            "top_ids": [hit["id"] for hit in hits],
        })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    if args.report.exists():
        parser.error("O relatório já existe. Escolha outro caminho.")
    index = json.loads(args.index.read_text(encoding="utf-8"))
    if not index["documents"]:
        parser.error("O índice precisa conter avaliações.")
    development = rank(index, DEV)
    thresholds = [value / 100 for value in range(30, 81)]
    threshold = max(thresholds, key=lambda value: (score(development, value), -abs(value - 0.55)))
    test = rank(index, TEST)
    report = dict(documents=len(index["documents"]), threshold=threshold,
                  dev_correct=score(development, threshold), test_correct=score(test, threshold),
                  development=development, test=test)
    with args.report.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, ensure_ascii=False, indent=2)
    print(json.dumps({key: value for key, value in report.items() if key not in ("development", "test")}))


if __name__ == "__main__":
    main()
