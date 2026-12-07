# Avaliação manual de recuperação e citações

Foram julgados os três primeiros resultados de cada método em três perguntas do teste do domínio, sobre o índice de 40.950 avaliações. O critério de relevância foi o comentário abordar diretamente o tema específico perguntado. Para a busca semântica, também foi aplicado o limiar de 0,55. Este recorte usa um único julgamento manual.

| Pergunta | Semântica | TF-IDF | Distinção usada no julgamento |
| --- | ---: | ---: | --- |
| Produto diferente do pedido | 3/3 | 0/3 | Troca de item em vez de item ausente |
| Entrega antes do prazo | 3/3 | 2/3 | Chegada antecipada em vez de pontualidade genérica |
| Dificuldade de falar com atendimento | 3/3 | 0/3 | Dificuldade de contato em vez de menção à loja ou ao atendimento |
| Total | 9/9 | 2/9 | Resultados relevantes entre os três primeiros de cada consulta |

Identificadores abreviados para reproduzir a conferência local:

| Tema | Semântica | TF-IDF |
| --- | --- | --- |
| Item trocado | 53734d4b, ee375547, 6a22bb1c | 1a1dc175, 2c236b9e, 78931856 |
| Entrega antecipada | 7eb26c83, 0a7e1755, 3694cf6c | 6633c732, ca804799, ae286ccf |
| Atendimento | f33bb342, 5e138552, 9670aefd | 6caecd37, 322de949, f1b89297 |

Antes do ajuste no prompt, duas das três afirmações geradas foram integralmente sustentadas. A terceira acertou a dificuldade de contato, mas atribuiu o atendimento à Olist sem que as fontes citadas identificassem essa empresa. O prompt passou a exigir que referências genéricas sejam preservadas e que atribuições sejam explícitas na fonte.

Na repetição das três perguntas, item trocado e entrega antecipada continuaram sustentados. No caso de atendimento, a resposta manteve a dificuldade de contato e passou a se referir genericamente à loja, com as mesmas três fontes. A formulação ficou menos clara do que os relatos originais sobre quem tentava contato. Como esses casos orientaram o ajuste, a repetição é uma verificação de regressão.

Na pergunta sobre antecipação, dois comentários recuperados têm a mesma frase e IDs distintos. Isso reduz a diversidade textual do contexto. Os resultados deste recorte não medem cobertura do corpus nem prevalência dos temas.

## Perguntas adicionais com o corte de 0,55

| Pergunta | Resultado observado |
| --- | --- |
| Há elogios à facilidade de montar o produto? | Resposta sustentada pelas três avaliações citadas |
| Há reclamações de cobrança em duplicidade? | Uma fonte relata duas cobranças. Outra menciona compra duplicada e a terceira expressa receio de cobrança, sem confirmá-la. A seleção de citações foi ampla demais |
| Qual gestor aprovou o orçamento de marketing da Olist? | Abstenção, sem avaliações acima do corte |
| Isso valeu a pena? | O sistema respondeu sobre preço sem saber a que “isso” se referia. A busca também recuperou um comentário composto apenas por pontuação |

O código agora solicita esclarecimento para a formulação vaga observada e exclui da recuperação textos compostos apenas por pontuação. Os testes automatizados cobrem essas regras.

## Verificação das fontes após a geração

Uma segunda chamada ao Qwen2.5 verifica cada par de afirmação e comentário. A aplicação descarta citações rejeitadas e se abstém se nenhuma afirmação conservar suporte. É uma segunda leitura pelo mesmo modelo, sujeita às suas limitações.

Na repetição sobre cobrança, o verificador removeu as duas fontes indiretas e manteve somente `13e7f45b`, que relata duas cobranças no cartão. A redação ainda ficou no plural embora tenha restado uma fonte; o resultado confirma um relato. Na pergunta sobre montagem, manteve uma fonte pertinente e descartou outras duas que a inspeção manual já havia considerado pertinentes. A pergunta sobre orçamento voltou a produzir abstenção.
