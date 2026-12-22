1. 最完整、覆盖最广：企业制度问答助手全流程
视频地址：https://www.bilibili.com/video/BV1oasJzbEw7/ UP主：大模型教程LLM ｜ 68 集

对应你列的知识点

基础：Token / Transformer / 训练演变、本地与 API 三种大模型调用方式、模型选型四步骤
Embedding：embedding 原理、主流中文模型对比与选型、实战加载与对比（第 4 章）
向量数据库：主流向量库对比、企业级要求、相似性搜索、索引优化、Chroma 与 Milvus 部署实战（第 5 章）
文档处理与分块：文本/表格/布局分析、递归文本分块、语义智能分块、制度问答数据读取与切割（第 6 章）
完整项目：企业员工制度问答助手——需求分析 → 技术选型 → 架构设计 → RAG baseline（第 7 章）
评估与调优：RAG 评估三步法、Ragas 框架实战评估（第 8 章，这是三个里唯一系统讲评估的）
进阶：稀疏 vs 稠密检索、Query2doc / HyDE / 子问题 / 查询改写、多索引增强、融合检索、Re-rank 重排序、迭代检索增强、Self-RAG，且每一点都有对应实战（第 9 章）
缺口：没有多轮对话记忆、没有多模态/GraphRAG。

2. 最偏工程落地：LangChain v1.2 私有知识库 + 多案例
视频地址：https://www.bilibili.com/video/BV1otokBpENn/ UP主：AI应用开发- ｜ 66 集

对应你列的知识点

RAG 主线：分片 → 索引 → 召回 → 重排 → 生成，以及检索优化上下（第 5–12 集）
LangChain 工程化：Models、ChatPromptTemplate、system_prompt、OutputParser、Chain/LCEL、RunnableLambda、结构化输出、Tool、Middleware（第 13–27 集）
RAG 实战组件：Document Loader、Document Splitter、EmbeddingModel、相似度算法 L2 / cosine / ip、ChromaDB、建筑行业知识问答系统（第 28–34 集）
案例：健康档案私有知识库构建与检索全流程（流程实操 + 源码解析）、零代码搭建 RAG 应用、Re-ranker、PDF 表格预处理、加载历史对话记忆并集成到项目（第 35–41 集）
工程化：RAG 商业化落地、常见问题、工程化本质、微调 vs RAG 如何选型（第 42–46 集）
Agentic RAG：ReAct RAG Agent（第 61 集）
缺口：没有系统的评估指标/Ragas 实战；混合检索讲得较少。

3. 最偏检索优化与多模态：把“不准”的 RAG 调准
视频地址：https://www.bilibili.com/video/BV1javhBvEUs/ UP主：赛博门外憨 ｜ 21 集

对应你列的知识点

基础：RAG 基础、从零构建简单 RAG 示例、分析简单 RAG 的问题（M1）
Embedding：分词、词表、句子嵌入、内容嵌入，全部动手实验（M2）
分块：语义分块（Semantic Chunking）、上下文检索、查询文档对齐、反向 HyDE（M3）
检索优化：混合检索、Re-ranking 重排序（M4）
多模态：多模态检索简介 + 多模态 PDF 检索动手实验，处理图文混排/图像图表（M4）
向量库：简介里明确包含向量库高效存储与索引构建的实战
缺口：不覆盖评估体系、多轮对话记忆和 Web 服务化；更适合作为“进阶补丁”而不是唯一主线。

建议学习顺序
BV1oasJzbEw7 打完整主线，尤其别跳过第 8 章的 Ragas 评估；
BV1otokBpENn 补 LangChain 工程化、对话记忆和 PDF 表格处理；
BV1javhBvEUs 最后补语义分块、HyDE、混合检索、重排序和多模态。
如果你更想要“带 Web 页面、能直接写到简历上的完整项目”，黑马这套可以作为备选补充：https://www.bilibili.com/video/BV1yjz5BLEoY/（67 集，含文本上传服务、知识库更新、离线/在线流程、聊天页面），但它基本不讲评估和重排序，所以没进前三。

1. 武哥聊编程｜AI Agentic RAG 高级企业知识库平台（五阶段全覆盖）
链接：https://www.bilibili.com/video/BV1oFbN6UEc5/ 规模：约 68 分钟（单集完整项目，属于其"AI 高级项目实战库"合集）

为什么最符合：这是唯一一个把面试官看重的五项工作全部产品化的项目，逐条对得上：

数据工程：父子分块、元数据过滤、PDF/Word/Excel/扫描件 OCR 解析，片段可人工修正
检索生成：向量+BM25+RRF 混合检索、Rerank 重排、查询改写（多查询/指代消解/HyDE）、父块回填、引用溯源
评估调优：LLM-as-judge 四指标（Context Recall / Context Precision / Faithfulness / Answer Relevancy）+ 召回调试台，同一批问题跑基线纯向量 0.7988 → 完整策略 0.9616，有策略对比看板——这正是"用数据证明优化、不靠我觉得变好了"
工程化：FastAPI+Uvicorn+Tortoise ORM+Vue3+ECharts，SSE 流式、MySQL+PGVector、登录权限、Agent 执行时间线可视化
评测集：手工录入 / 文档自动生成 / 点踩沉淀三种方式，带来源片段
我要是面试官，看到这个项目的简历会直接展开问。它是"地狱难度"，也是这五个里最该优先看的。

2. 雷哥AI｜Qwen3-8b 从零搭建本地 RAG 全流程（补数据工程 + 本地化工程）
链接：https://www.bilibili.com/video/BV1ch7WzwE5z 规模：约 20 分钟（单集）

内容证据（简介时间轴逐段核对）：架构介绍 → pgvector → qwen3-8b → embedding → 建表 → MinerU 解析 → 服务器端代码 → 前端代码 → 测试，还专门讲"数据扩展对模型准确度的影响"。一条线走完文档解析→向量化→入库→服务→前端→测试，且全本地化（Ollama 推理，数据不出域）。适合补"数据工程"和"工程化落地"这两环，尤其想讲清私有化部署的。

3. 沧海九粟｜RAG From Scratch 中文版（补检索生成 + 调优手段）
链接：https://www.bilibili.com/video/BV1dm41127jc/ 规模：5 集合集，每集约 30 分钟

内容证据（合集分集核对）：① RAG 概览 ② 优化原始提问 ③ 路由和高级查询 ④ 丰富索引结构 ⑤ 重排序上下文。它逐集讲的正是面试官追问的"Query 改写、路由、索引结构、Re-ranker"这些调优手段，且配可运行代码（GitHub 搜 limouren2000/llms-dev-study 的 llms-3 目录，有修正过包版本的可跑版）。补"检索与生成"环节的理论+代码深度最合适。

4. java1234官方｜Spring AI 2.0 的 RAG 企业内部知识库问答系统（补需求→上线闭环）
链接：https://www.bilibili.com/video/BV1Tj5v6JEtW/ 规模：5 讲 / 约 58 分钟

内容证据（分P核对）：第1讲需求分析与项目演示 → 第2讲建 SpringBoot4 后端 → 第3讲建 Vue3 前端 → 第4讲用 Cursor 规划方案 → 第5讲用 Cursor Agent 修 bug 完善功能。技术栈 SpringBoot4 + Spring AI 2.0 + Vue3 + Ollama(qwen3:4b + qwen3-embedding:4b)。它完整呈现了"从需求到可运行系统"的闭环，适合 Java 背景补"需求定义 + 工程化"这一环。

5. AI开发者-就爱瞎鼓捣｜一次搞懂 RAG 评估：LangChain / LlamaIndex / RAGAS（补评估专项）
链接：https://www.bilibili.com/video/BV1aZ421W7DB/ 规模：约 9 分钟（单集，属 RAG-LangChain 合集）

内容证据：这集专门讲三个权威评估框架和两个理解评估指标的视角；同合集还配了《如何使用 LangSmith 创建测试数据以及对 RAG 评估》（BV1qU411o73N）。它解决的是面试官最看重、但多数项目视频最跳过的一环——评测集怎么建、忠实度/相关度/召回怎么测。单独看它不算"做项目"，但作为第 1 个项目的评估模块补丁最合适。