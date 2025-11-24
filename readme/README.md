# Contextual AI Plugin

Contextual AI models including reranker and grounded language model (GLM) for Dify.

## Features

This plugin provides access to Contextual AI's advanced capabilities:

### Reranker
Contextual AI's reranker is the first with instruction-following capabilities to handle conflicts in retrieval. It is on the performance/cost Pareto frontier for industry-leading benchmarks like BEIR.

**Key Features:**
- **Instruction-following reranking**: Handle complex retrieval scenarios with custom instructions
- **BEIR performance/cost Pareto frontier**: Optimal balance of accuracy and efficiency
- **Multi-lingual support**: Handle documents in multiple languages
- **Metadata Integration**: Support for metadata to enhance ranking accuracy
- **High Performance**: Optimized for enterprise-scale document reranking

**Available Models:**
- `ctxl-rerank-v2-instruct-multilingual`
- `ctxl-rerank-v2-instruct-multilingual-mini`
- `ctxl-rerank-v1-instruct`

**Open Source Version**: We also provide an open source version of our reranker available on [Hugging Face](https://huggingface.co/collections/ContextualAI/contextual-ai-reranker-v2) under the CC-BY-NC-SA-4.0 license.

### Grounded Language Model (GLM)
Contextual AI's GLM (Grounded Language Model) is the most grounded language model in the world, making it the best language model to use for RAG and agentic use cases for which minimizing hallucinations is critical. To learn more about the GLM and the criticality of groundedness in enterprise AI, please see our [blog](https://contextual.ai/blog/introducing-grounded-language-model/).

**Key Features:**
- **Most Grounded Language Model**: The most grounded language model in the world
- **Grounded Generation**: Prioritizes faithfulness to knowledge sources over parametric knowledge
- **Reduced Hallucinations**: Engineered to minimize hallucinations in RAG applications
- **Knowledge Source Integration**: Requires knowledge sources to be specified for each model instance
- **Large Context**: Supports up to 32,000 tokens per request
- **Ideal for RAG and Agentic Use Cases**: Best choice when minimizing hallucinations is critical

## Installation

1. Install the plugin using Dify's plugin system
2. Configure your Contextual AI API key in the provider settings
3. Start using the reranker model in your Dify workflows

## Configuration

### API Key

Get your API key from [Contextual AI Dashboard](https://app.contextual.ai)

1. Sign up for a free trial at [app.contextual.ai](https://app.contextual.ai)
2. Navigate to API settings
3. Copy your API key
4. Enter it in the plugin credentials configuration

## Usage

### Reranker Model

The reranker model can be used in Dify workflows where document reranking is needed:

- Takes a query and a list of documents
- Ranks documents by relevance to the query
- Returns ranked documents with relevance scores
- **Supports instruction-following reranking** - Configure custom instructions in model credentials to specify ranking criteria

#### Instruction-Following Reranking

Configure a custom instruction when setting up the model that specifies how documents should be ranked. For example:

- "Rank by technical accuracy and relevance"
- "Prioritize recent documents"
- "Focus on documents with code examples"
- "Rank by credibility and source quality"

The instruction is configured in the model credentials and will be used for all reranking operations with that model instance.

### GLM Model

The GLM model can be used in Dify workflows where grounded, faithful responses are needed:

- Takes conversation messages (user and assistant messages)
- Uses specified knowledge sources to ground responses
- Returns responses that prioritize information from knowledge sources
- Supports system prompts for custom instructions
- Supports temperature, top_p, and max_tokens parameters

#### Model Parameters (GLM)

- **temperature** (0-1, default: 0): Controls randomness. Higher values can reduce groundedness.
- **top_p** (0-1, default: 0.9): Nucleus sampling parameter. Higher values can reduce groundedness.
- **max_tokens** (1-2048, default: 1024): Maximum number of tokens to generate.
- **avoid_commentary** (boolean, default: false): Whether to avoid additional commentary in responses.

#### Knowledge Sources (GLM)

**Required for GLM**: Each GLM model instance must have knowledge sources configured:

- Enter knowledge source IDs as a comma-separated list (e.g., `"source1,source2,source3"`)
- At least one knowledge source is required
- Knowledge sources are typically datastore IDs or other knowledge base identifiers from Contextual AI

## Model Properties

### Reranker
- **Context Size**: 8192 tokens
- **Model Type**: Rerank
- **Supported Formats**: Text documents
- **Models**: `ctxl-rerank-v1-instruct`, `ctxl-rerank-v2-instruct-multilingual`, `ctxl-rerank-v2-instruct-multilingual-mini`

### GLM
- **Context Size**: 32,000 tokens
- **Model Type**: LLM (Chat)
- **Supported Formats**: Text messages
- **Streaming**: Not supported (API limitation)
- **Models**: `v1`, `v2`

## API Documentation

For detailed API documentation, visit [Contextual AI Documentation](https://docs.contextual.ai/)

## License

MIT

## Limitations

### GLM Limitations
- **Streaming**: The GLM API does not support streaming responses. All responses are returned as complete text.
- **Tool Calling**: Tool calling is not supported by the GLM API.
- **Stop Sequences**: Stop sequences are not supported by the GLM API.
- **Token Counting**: The API does not return token usage information, so token counts cannot be estimated.

## Support

### Plugin Support

For plugin-related issues, bugs, or feature requests:
- **GitHub Issues**: [Report an issue](https://github.com/langgenius/dify-official-plugins/issues) (please mention "contextual_ai" plugin in your issue)
- **Email**: jinash.rouniyar@contextual.ai

### Contextual AI Service Support

For questions about Contextual AI's API services:
- [Contextual AI Documentation](https://docs.contextual.ai/)
- Email: glm-feedback@contextual.ai (for GLM), rerank-feedback@contextual.ai (for reranker)
