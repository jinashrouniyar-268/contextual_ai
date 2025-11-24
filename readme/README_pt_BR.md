# Plugin Contextual AI

Modelos Contextual AI incluindo reranker e modelo de linguagem fundamentado (GLM) para Dify.

## Recursos

Este plugin fornece acesso às capacidades avançadas da Contextual AI:

### Reranker
O reranker da Contextual AI é o primeiro com capacidades de seguir instruções para lidar com conflitos na recuperação. Está na fronteira de Pareto de desempenho/custo para benchmarks líderes da indústria como BEIR.

**Recursos Principais:**
- **Reranking que segue instruções**: Lide com cenários complexos de recuperação usando instruções personalizadas
- **Fronteira de Pareto de desempenho/custo BEIR**: Equilíbrio ideal entre precisão e eficiência
- **Suporte multilíngue**: Processe documentos em vários idiomas
- **Integração de Metadados**: Suporte para metadados para melhorar a precisão do ranking
- **Alto Desempenho**: Otimizado para reranking de documentos em escala empresarial

**Modelos Disponíveis:**
- `ctxl-rerank-v2-instruct-multilingual`
- `ctxl-rerank-v2-instruct-multilingual-mini`
- `ctxl-rerank-v1-instruct`

**Versão Open Source**: Também fornecemos uma versão open source do nosso reranker disponível no [Hugging Face](https://huggingface.co/collections/ContextualAI/contextual-ai-reranker-v2) sob a licença CC-BY-NC-SA-4.0.

### Modelo de Linguagem Fundamentado (GLM)
O GLM (Modelo de Linguagem Fundamentado) da Contextual AI é o modelo de linguagem mais fundamentado do mundo, tornando-o o melhor modelo de linguagem para usar em casos de uso RAG e agentes onde minimizar alucinações é crítico. Para saber mais sobre o GLM e a criticidade do fundamento na IA empresarial, consulte nosso [blog](https://contextual.ai/blog/introducing-grounded-language-model/).

**Recursos Principais:**
- **Modelo de Linguagem Mais Fundamentado**: O modelo de linguagem mais fundamentado do mundo
- **Geração Fundamentada**: Prioriza a fidelidade às fontes de conhecimento sobre o conhecimento paramétrico
- **Alucinações Reduzidas**: Projetado para minimizar alucinações em aplicações RAG
- **Integração de Fontes de Conhecimento**: Requer que fontes de conhecimento sejam especificadas para cada instância do modelo
- **Contexto Grande**: Suporta até 32.000 tokens por solicitação
- **Ideal para Casos de Uso RAG e Agentes**: Melhor escolha quando minimizar alucinações é crítico

## Instalação

1. Instale o plugin usando o sistema de plugins do Dify
2. Configure sua chave de API Contextual AI nas configurações do provedor
3. Comece a usar o modelo reranker em seus fluxos de trabalho do Dify

## Configuração

### Chave de API

Obtenha sua chave de API no [Painel Contextual AI](https://app.contextual.ai)

1. Inscreva-se para um teste gratuito em [app.contextual.ai](https://app.contextual.ai)
2. Navegue até as configurações de API
3. Copie sua chave de API
4. Insira-a na configuração de credenciais do plugin

## Uso

### Modelo Reranker

O modelo reranker pode ser usado em fluxos de trabalho do Dify onde o reranking de documentos é necessário:

- Recebe uma consulta e uma lista de documentos
- Classifica documentos por relevância à consulta
- Retorna documentos classificados com pontuações de relevância
- **Suporta reranking que segue instruções** - Configure instruções personalizadas nas credenciais do modelo para especificar critérios de classificação

#### Reranking que Segue Instruções

Configure uma instrução personalizada ao configurar o modelo que especifica como os documentos devem ser classificados. Por exemplo:

- "Classificar por precisão técnica e relevância"
- "Priorizar documentos recentes"
- "Focar em documentos com exemplos de código"
- "Classificar por credibilidade e qualidade da fonte"

A instrução é configurada nas credenciais do modelo e será usada para todas as operações de reranking com essa instância do modelo.

### Modelo GLM

O modelo GLM pode ser usado em fluxos de trabalho do Dify onde respostas fundamentadas e fiéis são necessárias:

- Recebe mensagens de conversa (mensagens de usuário e assistente)
- Usa fontes de conhecimento especificadas para fundamentar respostas
- Retorna respostas que priorizam informações de fontes de conhecimento
- Suporta prompts de sistema para instruções personalizadas
- Suporta parâmetros temperature, top_p e max_tokens

#### Parâmetros do Modelo (GLM)

- **temperature** (0-1, padrão: 0): Controla a aleatoriedade. Valores mais altos podem reduzir o fundamento.
- **top_p** (0-1, padrão: 0.9): Parâmetro de amostragem de núcleo. Valores mais altos podem reduzir o fundamento.
- **max_tokens** (1-2048, padrão: 1024): Número máximo de tokens a serem gerados.
- **avoid_commentary** (booleano, padrão: false): Se deve evitar comentários adicionais nas respostas.

#### Fontes de Conhecimento (GLM)

**Obrigatório para GLM**: Cada instância do modelo GLM deve ter fontes de conhecimento configuradas:

- Insira IDs de fontes de conhecimento como uma lista separada por vírgulas (por exemplo, `"source1,source2,source3"`)
- Pelo menos uma fonte de conhecimento é necessária
- Fontes de conhecimento são normalmente IDs de datastore ou outros identificadores de base de conhecimento da Contextual AI

## Propriedades do Modelo

### Reranker
- **Tamanho do Contexto**: 8192 tokens
- **Tipo de Modelo**: Rerank
- **Formatos Suportados**: Documentos de texto
- **Modelos**: `ctxl-rerank-v1-instruct`, `ctxl-rerank-v2-instruct-multilingual`, `ctxl-rerank-v2-instruct-multilingual-mini`

### GLM
- **Tamanho do Contexto**: 32.000 tokens
- **Tipo de Modelo**: LLM (Chat)
- **Formatos Suportados**: Mensagens de texto
- **Streaming**: Não suportado (limitação da API)
- **Modelos**: `v1`, `v2`

## Documentação da API

Para documentação detalhada da API, visite [Documentação Contextual AI](https://docs.contextual.ai/)

## Licença

MIT

## Limitações

### Limitações do GLM
- **Streaming**: A API GLM não suporta respostas de streaming. Todas as respostas são retornadas como texto completo.
- **Chamada de Ferramentas**: Chamadas de ferramentas não são suportadas pela API GLM.
- **Sequências de Parada**: Sequências de parada não são suportadas pela API GLM.
- **Contagem de Tokens**: A API não retorna informações de uso de tokens, então as contagens de tokens não podem ser estimadas.

## Suporte

### Suporte ao Plugin

Para problemas relacionados ao plugin, bugs ou solicitações de recursos:
- **GitHub Issues**: [Reportar um problema](https://github.com/jinashrouniyar-268/contextual_ai/issues) (por favor, mencione o plugin "contextual_ai" em seu problema)
- **E-mail**: jinash.rouniyar@contextual.ai

### Suporte ao Serviço Contextual AI

Para perguntas sobre os serviços de API da Contextual AI:
- [Documentação Contextual AI](https://docs.contextual.ai/)
- E-mail: glm-feedback@contextual.ai (para GLM), rerank-feedback@contextual.ai (para reranker)

