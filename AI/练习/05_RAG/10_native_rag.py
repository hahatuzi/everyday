import logging
from langchain_huggingface import HuggingFaceEmbeddings
from openai import OpenAI
from langchain_community.vectorstores import FAISS
# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("正在初始化嵌入模型。。。")
embedding_model = HuggingFaceEmbeddings(model_name = "BAAI/bge-small-zh-v1.5")

logger.info("正在加载本地向量数据库。。。")
vectordb = FAISS.load_local("vector_db",embeddings = embedding_model, allow_dangerous_deserialization=True)
logger.info("向量数据库加载成功")



def retriever(query:str) -> str:
    """

    :param query:
    :return:
    """
    logger.info(f"正在查询：{query}")
    result = vectordb.similarity_search(query=query, k = 5)
    logger.info("查询完成")

    combined_result = "\n\n".join([f"资料{i+1}:{res.page_content}" for i,res in enumerate(result)])
    return combined_result

# question = "孙悟空的两个师傅分别是谁？两个师傅分别是什么拜的？谁先谁后？"

question = "孙悟空收降了几个妖怪,他们分别是谁?"
context = retriever(question)

native_agent_prompt = f"""
根挥下面的问题和支持文档，给出一个全面的答案。
只回答所问的问题，回答应该简洁且与问题相关。
如果你无法找到信息，就如实回答。

Question:
{question}

{context}
"""

logger.info(f"native_agent_prompt完整提示词:\n {native_agent_prompt}")


client = OpenAI(api_key='sk-6f76', base_url="https://api.deepseek.com")
response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[{"role": "user", "content": native_agent_prompt}]
)
logger.info(response.choices[0].message.content)

# 孙悟空的两个师傅分别是**菩提祖师**和**唐僧**。
#
# - **拜菩提祖师**：资料中有明确描写，孙悟空到洞中见到菩提祖师后，赶紧跪下叩头拜师，菩提祖师给他取名“悟空”。这是**先**拜的师傅。
# - **拜唐僧**：资料中只称唐僧为“师父”，但未具体描写拜师经过。这是**后**拜的师傅。
#
# 所以先后顺序是：**先拜菩提祖师，后拜唐僧**。