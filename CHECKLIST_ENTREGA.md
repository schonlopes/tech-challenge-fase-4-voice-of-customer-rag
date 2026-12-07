# Revisão de entrega

| Item | Estado atual | Evidência |
| --- | --- | --- |
| Base real e preparação | Executadas | Olist, hash do CSV e 40.950 avaliações no README |
| RAG local sobre a base completa | Executado | EmbeddingGemma, Qwen2.5, modo interativo |
| Citações e abstenção | Demonstradas em casos locais | Avaliação manual e demonstração interativa |
| Avaliação de recuperação e fidelidade | Inicial | Seis perguntas de teste do limiar e inspeção manual de casos |
| Testes automatizados | Cinco passaram localmente | `python -m unittest discover -v` |
| GitHub Actions | Workflow definido | Confirmar execução após publicar |
| Revisão em cópia limpa do código versionado | Verificada para testes, preparação e TF-IDF | Exportação Git sem artefatos locais, cinco testes aprovados, regeneração de 40.950 documentos e consulta lexical |
| Histórico Git local | Criado | `main` com preparação e TF-IDF, `feat/rag-and-validation` com RAG e validação |
| GitHub público | Pendente | Conferir histórico, branches, PRs e acesso público após publicação |
| Vídeo de até sete minutos | Roteiro pronto | Gravar, conferir duração e disponibilizar o vídeo |
