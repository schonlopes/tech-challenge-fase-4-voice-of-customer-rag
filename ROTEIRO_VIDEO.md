# Roteiro de gravação | Tech Challenge Fase 4

Meta de gravação: 6min15s. Limite: 7min. Abra o README, a avaliação e a sessão interativa antes de gravar. Use a saída do terminal com os comentários estritamente necessários para demonstrar as citações.

## 0:00–0:45 | Problema de negócio

**Tela:** título do projeto e objetivo no README.

“Em um e-commerce, a nota de uma compra indica satisfação, mas os comentários explicam o motivo. Se um gestor quer saber se clientes relataram atraso, produto trocado ou dificuldade de atendimento, ler milhares de avaliações manualmente é demorado. Nosso projeto permite fazer essas perguntas em português e ver quais avaliações sustentam a resposta.”

## 0:45–1:35 | Base de conhecimento

**Tela:** seção de preparação.

“Usamos as avaliações públicas da Olist. A preparação gerou 40.950 documentos com comentário, nota, data e um identificador. Preservamos acentos e negações, removemos registros duplicados e aplicamos regras para ocultar e-mails e telefones em formatos reconhecidos. Os textos processados e os vetores ficam no ambiente local. O identificador permite rastrear a fonte usada na resposta.”

## 1:35–2:45 | Recuperação e geração

**Tela:** arquitetura no README.

“A pergunta é transformada em um vetor pelo EmbeddingGemma. Comparamos esse vetor com os comentários por similaridade cosseno. Quando o usuário informa um filtro de nota, ele é aplicado antes da seleção. Só os melhores resultados acima do limiar seguem para o Qwen. O modelo retorna afirmações associadas aos IDs das fontes. Uma segunda chamada verifica se cada comentário sustenta a afirmação. Se nenhuma afirmação conservar suporte, a aplicação se abstém.”

## 2:45–4:40 | Demonstração prática

**Tela:** sessão interativa aberta sobre o índice completo.

1. Pergunte **“Há reclamações de cobrança em duplicidade?”** Aguarde o resultado. Mostre a afirmação, o ID e o trecho sobre duas cobranças no cartão.
2. Pergunte **“Qual gestor aprovou o orçamento de marketing da Olist?”** Mostre a abstenção.
3. Pergunte **“Isso valeu a pena?”** Mostre o pedido de esclarecimento.

“No primeiro caso, o comentário sustenta a existência de um relato de cobrança duplicada. O resultado pode orientar uma investigação, e a frequência exigiria contagem em um universo definido. No segundo caso, o corpus de avaliações não traz evidência sobre uma aprovação interna. No terceiro, falta dizer qual produto ou aspecto da compra queremos avaliar.”

## 4:40–5:45 | Avaliação e decisões

**Tela:** relatório de avaliação.

“Em seis perguntas reservadas para testar o limiar, a decisão de avançar para geração ou se abster coincidiu com o esperado nos seis casos. Em outra inspeção, sobre três perguntas do domínio, a busca semântica retornou nove resultados relevantes entre os nove primeiros avaliados. O TF-IDF retornou dois. São recortes pequenos. No caso de cobrança, a segunda verificação retirou comentários sobre compra duplicada e receio de cobrança. Em montagem, a mesma verificação também descartou fontes pertinentes. Esse é um custo que precisamos medir em mais perguntas.”

## 5:45–6:15 | Fechamento

**Tela:** README e instruções de reprodução.

“A solução transforma avaliações históricas em uma base consultável e mantém cada resposta ligada a exemplos que o gestor pode inspecionar. Ela serve para levantar hipóteses e orientar investigações. O repositório reúne os comandos de reprodução, a comparação de recuperação, os testes e as limitações encontradas.”
