# RAG流程
PDF → PDF Parsing  → textcleaning,chunking  → VectorDatabases
Question  → VectorDatabases  → ParentPageRetrieval  → LLM ReRanking  → Relevant Context → Request  → Answer
          → Routing to relevant prompt  → Prompt collection  → prompt Template  → Request   → Answer
> 获胜方案在native RAG的基础上，加入了两个路由器和LLM重排序模块（LLM Reranking ）