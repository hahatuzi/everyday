import logging
from langchain_huggingface import HuggingFaceEmbeddings
from openai import OpenAI
from langchain_community.vectorstores import FAISS
from smolagents import ToolCallingAgent, OpenAIServerModel, tool, GradioUI

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("正在初始化嵌入模型。。。")
embedding_model = HuggingFaceEmbeddings(model_name = "BAAI/bge-small-zh-v1.5")

logger.info("正在加载本地向量数据库。。。")
vectordb = FAISS.load_local("vector_db",embeddings = embedding_model, allow_dangerous_deserialization=True)
logger.info("向量数据库加载成功")


@tool
def retriever(query:str) -> str:
    """
    根据用户的查询，执行向量数据库的相似性搜索，并返回结果的字符串表示形式
    Args:
        query: 要查询的字符串。此字符串将用于在向量数据库中进行相似性搜索。
    """
    logger.info(f"正在查询：{query}")
    result = vectordb.similarity_search(query=query, k = 5)
    logger.info("查询完成")

    combined_result = "\n\n".join([f"资料{i+1}:{res.page_content}" for i,res in enumerate(result)])
    return combined_result

question = "孙悟空的两个师傅分别是谁？两个师傅分别是什么拜的？谁先谁后？"

model = OpenAIServerModel(
    model_id = "deepseek-v4-pro",
    api_base="https://api.deepseek.com/v1",
    api_key='sk-6f76e'
)

agent = ToolCallingAgent(tools=[retriever], model = model, add_base_tools=False)

agent_rag_prompt = f"""
根挥你的知识库，回答以下问题。
请只回答问题，回答应该简洁且与问题相关。
如果你无法找到信息，不要放弃，尝试使用不同的参数再次调用你的 retriever 工具。
确保通过多次使用语义不同的查询来完全覆盖问题。
你的查询不应是问题，而是肯定形式的句子：例如：与其问"如何从 Hub 加载 bf16 模型?",不如问"从 Hub 加载 bf16 权重"。

Question:
{question}
"""

agent.run(agent_rag_prompt)

# Final answer:
# 孙悟空的两个师傅分别是菩提祖师和唐僧（唐三藏）。他先拜菩提祖师为师，在灵台方寸
# 山斜月三星洞学习长生不老术、七十二变和筋斗云；后来被如来佛祖压在五行山下五百年
# ，被唐僧救出后，拜唐僧为师，保护他西天取经。所以先后顺序是：先拜菩提祖师，后拜
# 唐僧。
# [Step 4: Duration 5.64 seconds| Input tokens: 13,153 | Output tokens: 1,173]