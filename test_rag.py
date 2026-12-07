import json
import unittest
from unittest.mock import patch

from rag import answer, retrieve


class RagTests(unittest.TestCase):
    def setUp(self):
        self.review = {"id": "r1", "score": 2, "text": "Entrega atrasada"}

    @patch("rag.embed", return_value=[[1, 0]])
    def test_retrieval_applies_score_and_similarity(self, _embed):
        index = {"model": "fake", "documents": [
            self.review, {"id": "r2", "score": 5, "text": "Ótimo"},
            {"id": "r3", "score": 1, "text": "Item quebrado"},
            {"id": "r4", "score": 1, "text": "?"}
        ], "vectors": [[1, 0], [1, 0], [0, 1], [1, 0]]}
        results = retrieve(index, "atraso", 5, 0.55, max_score=2)
        self.assertEqual([doc["id"] for doc in results], ["r1"])

    @patch("rag.ollama")
    def test_empty_evidence_skips_model(self, model):
        self.assertEqual(answer("pergunta", [], "fake")["status"], "insufficient_evidence")
        model.assert_not_called()

    @patch("rag.ollama")
    def test_vague_reference_requests_clarification(self, model):
        result = answer("Isso valeu a pena?", [self.review], "fake")
        self.assertEqual(result["status"], "clarification_needed")
        model.assert_not_called()

    @patch("rag.ollama")
    def test_source_must_be_in_retrieved_reviews(self, model):
        for source, expected in [("r1", "answered"), ("inventada", "insufficient_evidence")]:
            with self.subTest(source=source):
                model.side_effect = [
                    {"message": {"content": json.dumps({
                        "claims": [{"text": "Houve atraso.", "sources": [source]}]
                    })}},
                    {"message": {"content": '{"supported":[{"claim":0,"source":"r1"}]}'}},
                ]
                self.assertEqual(answer("atraso?", [self.review], "fake")["status"], expected)

    @patch("rag.ollama")
    def test_verifier_removes_weak_source_and_abstains_without_support(self, model):
        evidence = [self.review, {"id": "r2", "text": "Entrega no prazo"}]
        generated = {"message": {"content": (
            '{"claims":[{"text":"Houve atraso","sources":["r1","r2"]}]}'
        )}}
        for supported in [[{"claim": 0, "source": "r1"}], []]:
            model.side_effect = [generated, {"message": {"content": json.dumps({"supported": supported})}}]
            result = answer("atraso?", evidence, "fake")
            self.assertEqual([doc["id"] for doc in result["evidence"]], ["r1"] if supported else [])
            self.assertEqual(result["status"], "answered" if supported else "insufficient_evidence")
