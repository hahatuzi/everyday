import os
import numpy as np
import json
import fitz
import re
import dashscope
from openai import OpenAI
import config
def extract_text_from_pdf(pdf_path):
    #打开PDF文件
    document = fitz.open(pdf_path)
    # 初始化一个空字符串存储提取出的文本
    all_text = ""
    #遍历PDF中的每一页
    for page_num in range(document.page_count):
        page = document[page_num] # 获取页面
        text = page.get_text("text") # 从页面提取文本
        all_text += text # 将提取出的文本追加到al1_text字符串
    return all_text # 返回提取出来的文本

# 按照句子切分:正则表达式匹配中文句子结束的标点符号
def sentence_splitter(text_input):
    sentences = re.split(r"[。，？！.?!]", text_input)
    chunks = [sentence + (punctuation if punctuation else "") for sentence , punctuation in zip(sentences[::2], sentences[1::2])]
    for i, chunk in enumerate(chunks):
        print(f"块 {i+1}： {len(chunk)}: {chunk}")

# 按照块切分
def chunk_text(text_input, chunk_size, overlap_size):
    text_chunks=[] #初始化一个列表存储文本块
    # 循环遍历文本，步长为(chunk_size - overlap_size)
    for i in range(0, len(text_input), chunk_size - overlap_size):
        text_chunks.append(text_input[i:i + chunk_size]) # 追加从i到i+chunk_size的文本块到text_chunks列表
    return text_chunks #返回文本块列表
# 方式三：按照固定sentence数切分
client = OpenAI(api_key=config.BAILIAN_API_KEY, base_url=config.BAILIAN_BASE_URL)
pdf_path = "document/上海市居住证.pdf"
extracted_text = extract_text_from_pdf(pdf_path)
# print(extracted_text)
# sentence_splitter(extracted_text)
text_chunks = chunk_text(extracted_text, 100,10)
print(text_chunks)