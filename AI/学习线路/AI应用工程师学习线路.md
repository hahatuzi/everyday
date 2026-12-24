> 模型 ↔ 编排（Agent/Harness） ↔ 组件 ↔ 存储 ↔ 观测评估 ↔ 工程运维
【业务接入层】
├─ 前端：对话页面、SSE 流式、权限控制（RBAC）
└─ 业务后端：业务接口、多租户、鉴权、业务表单、任务管理
        ↓
【Agent 编排层（Agent Harness 所在层）】⭐ 重点
    核心：Agent、图编排（LangGraph / Spring AI Graph）、ReAct 循环、工具路由、记忆、规划、校验、状态流转、分支、循环、子Agent调度。LangGraph、Spring AI Graph 本身就是 Agent Harness；独立开源 Agent Harness 属于加分。**Agent 是 “任务执行者 / 智能体逻辑”；Agent Harness 是承载、运行、管控 Agent 的调度底座（运行环境）**
    ├─ Java 栈
    │  ├─ **Spring AI**
    |  |  ├─ ChatClient、`@Tool` 工具调用、Advisor 链路、向量存储抽象、结构化输出；
    |  |  ├─ 新版 Graph Agent：图式编排，对标 LangGraph
    |  |  └─ 模型抽象：OpenAI 兼容、DeepSeek、通义、本地模型统一接入。
    │  └─ LangChain4j：Java 版 LangChain，很多老 AI 项目在用，工具、RAG、记忆封装齐全。
    ├─ Python 栈（原型、调研、数据链路、Agent 复杂编排）
    │  ├─ **LangChain**
    |  |  ├─ 模块：Chain、Retrievers、Memory、Tools、Callbacks
    |  |  ├─ 进阶：LangGraph（图编排、循环 Agent、多 Agent 状态流转，Agentic RAG 主力）
    |  |  └─ 配套：LangSmith（观测、评估、Prompt 调试，非常重要）
    │  ├─ LlamaIndex：Hybrid 混合检索、Query改写、重排、Parent-Doc、GraphRAG
    │  ├─ Haystack：工业级 RAG 流水线，Pipeline 组件化，支持评估、不同检索后端，偏企业知识库。
    │  └─ CrewAI、AutoGen：AutoGen、CrewAI是多 Agent 分工框架：角色 Agent、任务编排、Agent 协商，适合复杂拆解任务。 它们内部也有自己的 Harness 调度逻辑。
    ├─ 标准协议：MCP（统一工具调用）
    └─ 能力：规划、反思、工具路由、记忆管理、停止条件（就是 Agent Harness 底座）
        ↓
【能力组件层】
    ├─ RAG 套件（RAG：可以是 Agent 的一个**工具**（Agentic RAG）；也可以独立跑固定流水线（Naive RAG，不属于 Agent））
    │  ├─ 文档摄入
    |  |  ├─ LlamaParse:LlamaIndex 官方文档解析，复杂 PDF 效果好。
    |  |  ├─ MinerU:负责把PDF、扫描件图片、Word、PPT、Excel、OFD、EPUB 等多种复杂文档转为结构化 Markdown
    |  |  ├─ Unstructured:Python，解析 PDF、Word、PPT、Markdown，自动分块。Docling
    |  |  ├─ **PDFPlumber、PyMuPDF**：PDF 文本提取。
    |  |  └─ **OCR 方案**：PaddleOCR、Tesseract、阿里云 OCR，扫描件、图片文档
    │  ├─ 检索：Hybrid 混合检索、Query改写、重排、Parent-Doc Retrieval、GraphRAG
    │  └─ 区分：Naive RAG（固定流水线） / Advanced RAG / Agentic RAG：把检索封装成工具，供给 Agent 编排层调用
    ├─ 工具能力：Function Calling、Text2SQL、业务接口调用,Function Calling是底层能力，Agent 依靠它调用工具
    └─ 多模态：图像理解、ASR、TTS
        ↓
【模型网关 & 接入适配层】
    ├─ LiteLLM / 自研模型网关：路由、重试、限流、预算、统一日志
    └─ 适配协议：OpenAI 兼容协议（DeepSeek、通义、vLLM 都走这套）
        ↓
【推理服务层】
    ├─ 公有模型 API：DeepSeek、通义、OpenAI
    └─ 私有化推理：vLLM、SGLang、TGI、Ollama、TensorRT-LLM
        ↓
【存储层】
    ├─ 向量数据库
    │  ├─ **Milvus**：国内最常用，分布式、分片、多租户、丰富过滤；企业知识库、多业务 RAG 首选。
    │  ├─ **Qdrant**：高性能、资源占用友好，API 简洁，很多创业项目、私有化项目。
    │  ├─ **Weaviate**：自带语义检索、实体链接，适合 GraphRAG、知识增强。
    │  ├─ **Chroma**：偏向开发原型、本地测试，不适合高并发生产。
    │  └─ **Pinecone**：云原生向量库，海外 SaaS 常用，国内一般不用。
    ├─ 图数据库（GraphRAG）：Neo4j（最主流，实体、关系存储，做知识图谱增强检索，解决多跳、关系类问题。）、NebulaGraph
    ├─ 检索辅助：Elasticsearch（BM25）
    ├─ 业务数据库：MySQL、PostgreSQL
    ├─ 缓存：Redis（Embedding缓存、会话缓存、限流）
    ├─ 文档/会话存储
    │  ├─ Elasticsearch：传统 BM25 关键词检索，做 Hybrid Search（稠密向量 + 稀疏关键词混合检索），存量业务已有 ES 时优先复用。
    │  └─ MongoDB、对象存储
    └─ 消息队列：Kafka / RocketMQ（异步文档解析、批量向量化）
        ↓
【评估 + 可观测 + 安全治理层】
    ├─ 评估
    │  ├─ **Ragas**：RAG 评估套件，召回、忠实度、答案相关性。
    │  ├─ **DeepEval**：幻觉检测、事实一致性、自动评测。
    │  └─ **LangSmith**：集调试、追踪、评估、Prompt 版本管理。
    ├─ 链路监控：Langfuse(开源可观测，替代自建日志，支持 LLM 耗时、Token、成本统计)、OpenTelemetry + Prometheus + Grafana
    ├─ 安全防护：提示注入防护、内容审核、数据脱敏、知识库权限隔离
    └─ 成本管控：Token 统计、模型分级路由、缓存策略
        ↓
【基础设施 & 交付层】
    ├─ 容器：Docker、K8s
    └─ CI/CD：Harness（DevOps 流水线，非 Agent Harness，按需学）
