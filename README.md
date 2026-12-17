# Voice of Customer Intelligence com RAG

## Apresentação da entrega

- [Vídeo da demonstração (MP4, 5min44s)](output/presentation/Tech%20Challenge%20Fase%204%20-%20Willian%20Sch%C3%B6n%20Lopes.mp4)
- [Slides da apresentação (PowerPoint)](output/presentation/Voice%20of%20Customer%20-%20Tech%20Challenge%20Fase%204.pptx)

Se o GitHub não reproduzir o vídeo na página, use a opção de download do arquivo.

Tech Challenge da Fase 4. O objetivo é investigar elogios e reclamações nas avaliações da Olist e mostrar quais comentários sustentam cada resposta.

## Preparação das avaliações

Após obter o arquivo `olist_order_reviews_dataset.csv` do conjunto indicado no enunciado, execute com Python:

```text
python prepare_reviews.py data/olist_order_reviews_dataset.csv artifacts/reviews.jsonl
```

Cada documento representa uma avaliação com comentário. O script preserva acentos, negações, título, nota e data da avaliação, normaliza espaços e exclui duplicatas da mesma avaliação. E-mails e telefones com formatos reconhecidos são ocultados. A cobertura dessas regras é parcial, então os arquivos de dados e os índices devem ficar locais. O identificador permite relacionar as citações com os documentos do índice sem exibir os IDs de pedidos.

## Execução local do protótipo

Com o Ollama em execução e modelos de embeddings e de chat instalados localmente, execute:

```text
python rag.py index artifacts/reviews.jsonl artifacts/index.json --embedding-model embeddinggemma
python rag.py ask artifacts/index.json "O que relatam sobre atrasos?" --chat-model qwen2.5:3b --threshold 0.55 --max-score 2
```

O limiar `0.55` é ilustrativo e precisa de calibração. O índice local armazena vetores normalizados e metadados. A busca usa similaridade cosseno exata, com filtro opcional de nota antes da seleção. O gerador devolve afirmações estruturadas com IDs de avaliações e se abstém quando faltam fontes ou a saída é inválida. A checagem dos IDs verifica rastreabilidade. A sustentação de cada afirmação pelo comentário precisa ser avaliada separadamente.

### Avaliação do limiar de recuperação

```text
python -X utf8 evaluate.py artifacts/index-pilot.json artifacts/gate-pilot.json
python -X utf8 evaluate.py artifacts/index-full.json artifacts/gate-full.json
```

O protocolo seleciona o limiar em seis perguntas de desenvolvimento e mede a decisão de seguir para geração em outras seis. A métrica contabiliza a passagem pelo limiar em perguntas do domínio e a rejeição em perguntas sem suporte esperado. Ela mede a decisão da etapa de recuperação; a qualidade das fontes e a fidelidade da resposta exigem inspeção própria. No índice piloto, o limiar de 0,55 acertou 6/6 em desenvolvimento e 5/6 no teste. A pergunta sobre dificuldades de atendimento ficou abaixo do corte.

No índice completo de 40.950 avaliações, o limiar escolhido permaneceu em 0,55, com 6/6 em desenvolvimento e 6/6 no teste. Em dois testes de ponta a ponta, a pergunta sobre atrasos gerou uma afirmação com cinco citações, enquanto a pergunta sobre lucro líquido retornou abstenção sem recuperar avaliações acima do corte. O índice JSON ocupa cerca de 704 MB e fica em `artifacts/`. Os seis casos de teste dão uma verificação inicial e não permitem estimar a precisão em uso geral.

## Arquitetura e avaliação

Depois da geração, uma segunda chamada ao modelo verifica o suporte de cada par de afirmação e fonte. Citações rejeitadas são retiradas. Afirmações que perdem todas as fontes são descartadas. Essa verificação acrescenta uma chamada ao modelo e pode descartar comentários pertinentes.

A [avaliação manual](AVALIACAO.md) compara a relevância dos três primeiros resultados da busca semântica e do TF-IDF. Ela também registra uma atribuição sem suporte encontrada na geração, a correção e o resultado da repetição.

### Demonstração interativa

```text
python -X utf8 rag.py chat artifacts/index-full.json --chat-model qwen2.5:3b --threshold 0.55 --top-k 3
```

O comando carrega o índice uma vez e recebe perguntas independentes até `/sair`. Cada resposta exibe o estado, as afirmações e as fontes utilizadas. No teste local, o índice completo levou 14,1 s para carregar. Na mesma sessão, o caso de cobrança demorou 5,5 s, a abstenção sobre orçamento 2,0 s, e o pedido de esclarecimento 1,9 s. Os tempos correspondem a uma execução neste computador.

A busca lexical pode ser executada antes da instalação do Ollama:

```text
python -X utf8 lexical.py artifacts/reviews.jsonl "atraso na entrega"
```

A execução inicial preparou 40.950 avaliações. O SHA-256 do CSV de origem é `012b61c7593e34f51fa614efdf802b9c7056ce6aae5307ddb93236e7cfc797d7`.

### Piloto com dados reais

Ollama 0.40.21, EmbeddingGemma e Qwen2.5 3B. Para reproduzir sobre a amostra determinística:

```text
python -X utf8 rag.py index artifacts/reviews.jsonl artifacts/index-pilot.json --embedding-model embeddinggemma --limit 192
python -X utf8 smoke_pilot.py
```

Com limiar de 0,55, a pergunta sobre atrasos recuperou seis avaliações com notas até 2 e gerou uma afirmação citada sobre atraso. A inspeção encontrou relatos diretos de prazo descumprido e relatos de não recebimento. A pergunta sobre a órbita de Netuno não encontrou avaliações acima do limiar e retornou abstenção. O piloto cobre dois casos e ainda requer avaliação de relevância e fidelidade em um conjunto independente.

Pergunta → filtros de nota e data, quando solicitados → recuperação por embeddings → seleção de comentários → contexto com identificadores → resposta com citações ou abstenção.

Comparar a recuperação semântica com TF-IDF antes de escolher a estratégia final. Ajustar o limiar de relevância em perguntas de desenvolvimento e reservar outro conjunto para medir a recuperação, a fidelidade por afirmação e a abstenção em perguntas sem suporte. Verificar se cada citação está entre os documentos recuperados e anotar se ela sustenta a afirmação correspondente.

Para perguntas sobre frequência, definir o universo e contar ocorrências nesse universo. Comentários recuperados para uma pergunta servem como evidência qualitativa e não fornecem a prevalência na base.

## Entrega

O repositório público deve trazer código, instruções de reprodução, decisões de arquitetura e exemplos reais. O vídeo de até sete minutos deve demonstrar a recuperação, as citações e um caso de abstenção. Na revisão final, incluir testes, CI, histórico de desenvolvimento e evidências da execução real.
