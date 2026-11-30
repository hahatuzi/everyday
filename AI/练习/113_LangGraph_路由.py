from typing import TypedDict, Literal, Annotated

from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import StateGraph, MessagesState
from langgraph.constants import START,END
from IPython.display import display,Image
from langgraph.types import Command

# 创建State
model = init_chat_model(
    model="",
    extra_body = {"thinking":{"type":"disabled"}}
)
# 2.创建state
class IntentState(MessagesState):
    intent: str # 意图识别
# 3.创建Node
query = "上海今天的天气怎么样"
def intent_node(state:IntentState):
    messages = f'''
    根据用户的请求判断用户意图，可选意图，weather,translate,caht.
    
    user_query:{query}
    '''
    response = model.invoke(messages)
    return {"intent": response.text}

def chat_node(state:IntentState):
    response = llm.invoke(state['messages'])
    return {"messages":[response]}

def weather_node(state:IntentState):
    return {"messagess":[AIMessage("今天天气晴朗，温度25°")]}
def translate_node(state:IntentState):
    message = f'''
    根据用户的要求翻译，直接返回翻译的内容，不要有任何解释
    user_query:{state['messages'][-1].content}
    '''
    response = llm.invoke(message)
    return {"messages":[response]}

def intent_route(state:IntentState) -> Literal["chat", "weather", "translate"]:
    return state["intent"]


builder = StateGraph(LLMState)

builder.add_node("router", intent_node)
builder.add_node("chat", chat_node)4
builder.add_node("weather", weather_node)
builder.add_node("translate", translate_node)

builder.add_edge(START, "router")
builder.add_conditional_edges("router", intent_route)
builder.add_edge('chat', END)
builder.add_edge('weather', END)
builder.add_edge('translate', END)

graph = builder.compile()
display(Image(graph.get_graph(xray = True).draw_mermaid_png()))
result = graph.invoke({"messages": [HumanMessage("hello")]})
print(result)