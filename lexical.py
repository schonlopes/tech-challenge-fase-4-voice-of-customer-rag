"""TF-IDF baseline over the prepared reviews."""
import argparse
from collections import Counter
import heapq
import json
import math
from pathlib import Path
import re


def terms(text):
    return Counter(re.findall(r"[^\W_]+", text.casefold()))


def search(documents, question, top_k):
    counts = [terms(doc["title"] + " " + doc["text"]) for doc in documents]
    frequencies = Counter(term for row in counts for term in row)
    idf = {term: 1 + math.log((1 + len(documents)) / (1 + count))
           for term, count in frequencies.items()}

    def vector(counts):
        return {term: count * idf[term] for term, count in counts.items() if term in idf}

    query = vector(terms(question))
    query_norm = math.hypot(*query.values())
    if not query_norm:
        return []

    def matches():
        for doc, row in zip(documents, counts, strict=True):
            weights = vector(row)
            dot = sum(value * weights.get(term, 0) for term, value in query.items())
            if dot:
                yield dict(doc, similarity=dot / (query_norm * math.hypot(*weights.values())))

    return heapq.nsmallest(top_k, matches(), key=lambda match: (-match["similarity"], match["id"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("question")
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()
    if args.top_k < 1 or not args.question.strip():
        parser.error("Informe uma pergunta e um top-k positivo.")
    with args.corpus.open(encoding="utf-8") as stream:
        documents = [json.loads(line) for line in stream if line.strip()]
    print(json.dumps(search(documents, args.question, args.top_k), ensure_ascii=False, indent=2))
