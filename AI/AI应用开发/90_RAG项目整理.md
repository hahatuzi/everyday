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