# Contextual AI 插件

适用于 Dify 的 Contextual AI 模型，包括重排序器和接地语言模型（GLM）。

## 功能特性

本插件提供 Contextual AI 的高级功能：

### 重排序器
Contextual AI 的重排序器是首个具有指令跟随能力的重排序器，可处理检索中的冲突。它在 BEIR 等业界领先基准测试中处于性能/成本帕累托前沿。

**主要特性：**
- **指令跟随重排序**：使用自定义指令处理复杂的检索场景
- **BEIR 性能/成本帕累托前沿**：准确性和效率的最佳平衡
- **多语言支持**：处理多种语言的文档
- **元数据集成**：支持元数据以增强排序准确性
- **高性能**：针对企业级文档重排序进行优化

**可用模型：**
- `ctxl-rerank-v2-instruct-multilingual`
- `ctxl-rerank-v2-instruct-multilingual-mini`
- `ctxl-rerank-v1-instruct`

**开源版本**：我们还在 [Hugging Face](https://huggingface.co/collections/ContextualAI/contextual-ai-reranker-v2) 上提供重排序器的开源版本，采用 CC-BY-NC-SA-4.0 许可证。

### 接地语言模型（GLM）
Contextual AI 的 GLM（接地语言模型）是世界上最接地的语言模型，使其成为用于 RAG 和代理用例的最佳语言模型，在这些用例中最小化幻觉至关重要。要了解更多关于 GLM 以及接地性在企业 AI 中的重要性，请参阅我们的[博客](https://contextual.ai/blog/introducing-grounded-language-model/)。

**主要特性：**
- **最接地的语言模型**：世界上最接地的语言模型
- **接地生成**：优先考虑对知识源的忠实度，而非参数知识
- **减少幻觉**：专为最小化 RAG 应用中的幻觉而设计
- **知识源集成**：需要为每个模型实例指定知识源
- **大上下文**：每个请求支持最多 32,000 个令牌
- **适用于 RAG 和代理用例**：在最小化幻觉至关重要时的最佳选择

## 安装

1. 使用 Dify 的插件系统安装插件
2. 在提供程序设置中配置您的 Contextual AI API 密钥
3. 开始在 Dify 工作流中使用重排序器模型

## 配置

### API 密钥

从 [Contextual AI 仪表板](https://app.contextual.ai) 获取您的 API 密钥

1. 在 [app.contextual.ai](https://app.contextual.ai) 注册免费试用
2. 导航到 API 设置
3. 复制您的 API 密钥
4. 在插件凭据配置中输入它

## 使用方法

### 重排序器模型

重排序器模型可在需要文档重排序的 Dify 工作流中使用：

- 接收查询和文档列表
- 根据与查询的相关性对文档进行排序
- 返回带有相关性分数的排序文档
- **支持指令跟随重排序** - 在模型凭据中配置自定义指令以指定排序标准

#### 指令跟随重排序

在设置模型时配置自定义指令，指定应如何对文档进行排序。例如：

- "按技术准确性和相关性排序"
- "优先考虑最近的文档"
- "专注于包含代码示例的文档"
- "按可信度和来源质量排序"

指令在模型凭据中配置，将用于该模型实例的所有重排序操作。

### GLM 模型

GLM 模型可在需要接地、忠实响应的 Dify 工作流中使用：

- 接收对话消息（用户和助手消息）
- 使用指定的知识源来接地响应
- 返回优先考虑知识源信息的响应
- 支持用于自定义指令的系统提示
- 支持 temperature、top_p 和 max_tokens 参数

#### 模型参数（GLM）

- **temperature** (0-1，默认值：0)：控制随机性。较高的值可能会降低接地性。
- **top_p** (0-1，默认值：0.9)：核采样参数。较高的值可能会降低接地性。
- **max_tokens** (1-2048，默认值：1024)：要生成的最大令牌数。
- **avoid_commentary** (布尔值，默认值：false)：是否避免响应中的额外评论。

#### 知识源（GLM）

**GLM 必需**：每个 GLM 模型实例必须配置知识源：

- 以逗号分隔的列表形式输入知识源 ID（例如，`"source1,source2,source3"`）
- 至少需要一个知识源
- 知识源通常是来自 Contextual AI 的数据存储 ID 或其他知识库标识符

## 模型属性

### 重排序器
- **上下文大小**：8192 个令牌
- **模型类型**：重排序
- **支持的格式**：文本文档
- **模型**：`ctxl-rerank-v1-instruct`、`ctxl-rerank-v2-instruct-multilingual`、`ctxl-rerank-v2-instruct-multilingual-mini`

### GLM
- **上下文大小**：32,000 个令牌
- **模型类型**：LLM（聊天）
- **支持的格式**：文本消息
- **流式传输**：不支持（API 限制）
- **模型**：`v1`、`v2`

## API 文档

有关详细的 API 文档，请访问 [Contextual AI 文档](https://docs.contextual.ai/)

## 许可证

MIT

## 限制

### GLM 限制
- **流式传输**：GLM API 不支持流式响应。所有响应都作为完整文本返回。
- **工具调用**：GLM API 不支持工具调用。
- **停止序列**：GLM API 不支持停止序列。
- **令牌计数**：API 不返回令牌使用信息，因此无法估算令牌计数。

## 支持

### 插件支持

有关插件相关问题、错误或功能请求：
- **GitHub Issues**：[报告问题](https://github.com/langgenius/dify-official-plugins/issues)（请在您的问题中提及 "contextual_ai" 插件）
- **电子邮件**：jinash.rouniyar@contextual.ai

### Contextual AI 服务支持

有关 Contextual AI API 服务的问题：
- [Contextual AI 文档](https://docs.contextual.ai/)
- 电子邮件：glm-feedback@contextual.ai（用于 GLM），rerank-feedback@contextual.ai（用于重排序器）
