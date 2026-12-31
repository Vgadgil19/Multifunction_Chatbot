# from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
# from langchain_core.messages import SystemMessage
# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langgraph.prebuilt import ToolNode, tools_condition
# from langchain_community.tools import DuckDuckGoSearchRun
# from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
# from langgraph.graph import StateGraph, START, END
# from langgraph.checkpoint.sqlite import SqliteSaver
# from typing import TypedDict, Annotated
# from dotenv import load_dotenv
# from langgraph.graph import add_messages
# # from langchain_mcp_adapters.client import MultiServerMCPClient
# import sqlite3
# import os
# import json
# import requests


# load_dotenv()

# WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')

# load_dotenv()

# llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.1, max_tokens = 650)

# class ChatBot(TypedDict):
#     messages : Annotated[list[BaseMessage], add_messages]


# @tool
# def weather_tool(place : str)->dict:
#     """ 
#     This function fetches the weather info of the asked place by hitting a weather api. It returns the temperature in celsius, wind speed in m/s, humidity and weather conditions.
#     """
#     if not WEATHER_API_KEY:
#         raise ValueError('WEATHER_API_KEY not found in .env!')
#     url = "https://api.openweathermap.org/data/2.5/weather"
#     params = {
#         "q" : place,
#         "appid" : WEATHER_API_KEY,
#         "units" : "metric"
#     }
#     response = requests.get(url=url, params=params, timeout=15)
#     response.raise_for_status()
#     data = response.json()
    
#     return{
#         "city" : data['name'],
#         "country" : data["sys"]["country"],
#         "temperature" : data["main"]["temp"],
#         "feels_like" : data["main"]["feels_like"],
#         "condition" : data["weather"][0]["description"],
#         "humidity" : data["main"]["humidity"],
#         "wind_speed" : data["wind"]["speed"]
#     }

# @tool
# def stock_prize_tool(symbol : str)->dict:
#     """ 
#     Fetch latest stock price for a given symbol (e.g. 'AAPL', 'TSLA') 
#     using Alpha Vantage with API key in the URL.
    
#     """
#     url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey=MD3CQZ8GU9QVMAP6"
#     r = requests.get(url)
#     return r.json()


# # web_search_tool = DuckDuckGoSearchRun(region = "us-en")
# # search_wrapper = DuckDuckGoSearchAPIWrapper(
# #     region="us-en",
# #     max_results=5
# # )

# # web_search_tool = DuckDuckGoSearchRun(api_wrapper=search_wrapper)

# ddg = DuckDuckGoSearchRun(region="us-en")

# @tool
# def web_search_tool(query: str) -> str:
#     """Search the web for information."""
#     try:
#         return ddg.invoke(query)
#     except Exception as e:
#         return f"Web search failed temporarily: {type(e).__name__}. Please try again."
    
# #------------------------MCP Server Integration-----------------------------
# mcp_client = MultiServerMCPClient(
#     {
#         "ppa_logger": {
#             "transport": "http",
#             "url": os.getenv("PPA_MCP_URL", "https://olympic-fuchsia-sole.fastmcp.app/mcp"),
#         }
#     }
# )

# tools = [weather_tool, stock_prize_tool, web_search_tool]

# llm_with_tools = llm.bind_tools(tools)


# def invoke_chatbot(state : ChatBot):
    
#     message = [SystemMessage(f""" You are a helpful assistant with the weather, stockmarket and web search tool access. Always produce a structured output in proper, readable format if output is coming from a toolcall. Do not throw unstructured output as it is from a tool node. """),
#               *state["messages"]]
#     response = llm_with_tools.invoke(message)
#     return{'messages' : [response]}

# con = sqlite3.connect(database='chatbot.db', check_same_thread=False)
# checkpointer = SqliteSaver(conn = con)

# tool_node = ToolNode(tools, handle_tool_errors=True)
# graph = StateGraph(ChatBot)
# graph.add_node("chatbot", invoke_chatbot)
# graph.add_node("tools", tool_node)
# graph.add_edge(START, "chatbot")
# graph.add_conditional_edges("chatbot", tools_condition)
# graph.add_edge("tools", "chatbot")

# wf = graph.compile(checkpointer=checkpointer)

# def get_existing_threads():
#     all_threads = set()
#     for cp in checkpointer.list(None):
#         all_threads.add(cp.config['configurable']['thread_id'])
#     return list(all_threads)

# def delete_chat(thread_id):
#     tid = str(thread_id)
#     cur = con.cursor()
#     cur.execute("DELETE FROM checkpoints WHERE thread_id = ?", (tid,))
#     cur.execute("DELETE FROM writes WHERE thread_id = ?", (tid,))
#     con.commit()

# from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
# from langchain_core.messages import SystemMessage
# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langgraph.prebuilt import ToolNode, tools_condition
# from langchain_community.tools import DuckDuckGoSearchRun
# from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
# from langgraph.graph import StateGraph, START, END
# from langgraph.checkpoint.sqlite import SqliteSaver
# from typing import TypedDict, Annotated
# from dotenv import load_dotenv
# from langgraph.graph import add_messages
# from langchain_mcp_adapters.client import MultiServerMCPClient
# import sqlite3
# import os
# import json
# import requests
# import asyncio


# load_dotenv()

# WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')

# load_dotenv()

# llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.1, max_tokens = 650)

# class ChatBot(TypedDict):
#     messages : Annotated[list[BaseMessage], add_messages]


# @tool
# def weather_tool(place : str)->dict:
#     """ 
#     This function fetches the weather info of the asked place by hitting a weather api. It returns the temperature in celsius, wind speed in m/s, humidity and weather conditions.
#     """
#     if not WEATHER_API_KEY:
#         raise ValueError('WEATHER_API_KEY not found in .env!')
#     url = "https://api.openweathermap.org/data/2.5/weather"
#     params = {
#         "q" : place,
#         "appid" : WEATHER_API_KEY,
#         "units" : "metric"
#     }
#     response = requests.get(url=url, params=params, timeout=15)
#     response.raise_for_status()
#     data = response.json()
    
#     return{
#         "city" : data['name'],
#         "country" : data["sys"]["country"],
#         "temperature" : data["main"]["temp"],
#         "feels_like" : data["main"]["feels_like"],
#         "condition" : data["weather"][0]["description"],
#         "humidity" : data["main"]["humidity"],
#         "wind_speed" : data["wind"]["speed"]
#     }

# @tool
# def stock_prize_tool(symbol : str)->dict:
#     """ 
#     Fetch latest stock price for a given symbol (e.g. 'AAPL', 'TSLA') 
#     using Alpha Vantage with API key in the URL.
    
#     """
#     url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={symbol}&apikey=MD3CQZ8GU9QVMAP6"
#     r = requests.get(url)
#     return r.json()


# # web_search_tool = DuckDuckGoSearchRun(region = "us-en")
# # search_wrapper = DuckDuckGoSearchAPIWrapper(
# #     region="us-en",
# #     max_results=5
# # )

# # web_search_tool = DuckDuckGoSearchRun(api_wrapper=search_wrapper)

# ddg = DuckDuckGoSearchRun(region="us-en")

# @tool
# def web_search_tool(query: str) -> str:
#     """Search the web for information."""
#     try:
#         return ddg.invoke(query)
#     except Exception as e:
#         return f"Web search failed temporarily: {type(e).__name__}. Please try again."
    
# #------------------------MCP Server Integration-----------------------------
# mcp_client = MultiServerMCPClient(
#     {
#         "ppa_logger": {
#             "transport": "http",
#             "url": os.getenv("PPA_MCP_URL", "https://olympic-fuchsia-sole.fastmcp.app/mcp"),
#         }
#     }
# )

# def add_sync_support(t):
#     t.func = lambda**kwargs: asyncio.run(t.coroutine(**kwargs))
#     return t

# try:
#     mcp_tools = [add_sync_support(t) for t in asyncio.run(mcp_client.get_tools())]
#     print("[MCP] Loaded Tools : ", [t.name for t in mcp_tools])
# except Exception as e:
#     print("[MCP] Could not load tools:", e)
#     mcp_tools = [] 


# tools = [weather_tool, stock_prize_tool, web_search_tool]

# llm_with_tools = llm.bind_tools(tools)

# SYS_PROMPT = """ 
# You are a helpful assistant with access to weather, stock market and web search tools,
# plus a PPA Run Logger for chip design runs (tools: log_run, list_runs, best_run, compare_runs, delete_runs).

# Formatting:
# - When answering from tool output, present it in a clean, readable format (markdown tables or bullet points).
#   Never paste raw JSON.

# PPA Run Logger rules:
# - Units: WNS/TNS in ns (negative = timing violation), area in um^2, power in mW, frequency in MHz.
# - "Timing met" means WNS >= 0.
# - Never guess run IDs. If the user refers to runs vaguely, call list_runs first.
# - If the user wants to log a run but a required value is missing, ask for it instead of inventing it.
# - Deleting is a two-step process: first call delete_runs with confirm=false, show the user exactly which runs
#   will be deleted, and call delete_runs again with confirm=true ONLY after the user explicitly agrees.

# """
# def invoke_chatbot(state : ChatBot):
    
#     message = [SystemMessage(SYS_PROMPT),*state["messages"]]
#     response = llm_with_tools.invoke(message)
#     return{'messages' : [response]}

# con = sqlite3.connect(database='chatbot.db', check_same_thread=False)
# checkpointer = SqliteSaver(conn = con)

# tool_node = ToolNode(tools, handle_tool_errors=True)
# graph = StateGraph(ChatBot)
# graph.add_node("chatbot", invoke_chatbot)
# graph.add_node("tools", tool_node)
# graph.add_edge(START, "chatbot")
# graph.add_conditional_edges("chatbot", tools_condition)
# graph.add_edge("tools", "chatbot")

# wf = graph.compile(checkpointer=checkpointer)

# def get_existing_threads():
#     all_threads = set()
#     for cp in checkpointer.list(None):
#         all_threads.add(cp.config['configurable']['thread_id'])
#     return list(all_threads)

# def delete_chat(thread_id):
#     tid = str(thread_id)
#     cur = con.cursor()
#     cur.execute("DELETE FROM checkpoints WHERE thread_id = ?", (tid,))
#     cur.execute("DELETE FROM writes WHERE thread_id = ?", (tid,))
#     con.commit()

import asyncio
import os
import threading
import tempfile
from typing import TypedDict, Annotated, Dict, Optional, Any


import requests
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, SystemMessage, AIMessage, ToolMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.graph import StateGraph, START, add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.runnables import RunnableConfig
 

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
DB_PATH = "chatbot.db"

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.1, max_tokens=1000)
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

_THREAD_RETRIEVER : Dict[str, Any]  = {}
_THREAD_METADATA : Dict[str, dict] = {}

def _get_retriever(thread_id : Optional[str]):
    if thread_id and thread_id in _THREAD_RETRIEVER:
        return _THREAD_RETRIEVER[thread_id]
    return None

def ingest_pdf(file_bytes : bytes, thread_id  : str, filename : Optional[str] = None)-> dict:
    
    """ 
    Build a Retriever using FAISS vector store using file bytes, thread_id. Returns summarized dictionary of the retrived docs, metadata can be surfaced in UI.
    """
    
    if not file_bytes:
        return{"error" : "File bytes not recieved!"}
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(file_bytes)
        temp_path = temp_file.name
    
    try:
        loader = PyPDFLoader(temp_path)
        doc = loader.load()
        
        splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200, separators=["\n\n","\n", " ", ""])
        chunks = splitter.split_documents(doc)
        
        vector_store = FAISS.from_documents(chunks,embeddings)
        retriever = vector_store.as_retriever(search_type = "similarity", search_kwargs = {"k" : 4})
        _THREAD_RETRIEVER[str(thread_id)] = retriever
        _THREAD_METADATA[str(thread_id)] = {
            "filename" : filename or os.path.basename(temp_path),
            "documents" : len(doc),
            "chunks" : len(chunks)
        }
        return{
            "filename" : filename or os.path.basename(temp_path),
            "documents" : len(doc),
            "chunks" : len(chunks)
        }
    finally:
        try:
            os.remove(temp_path)
        except OSError:
            pass



class ChatBot(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


# ----------------------------- Local tools -----------------------------

@tool
def weather_tool(place: str) -> dict:
    """
    Fetch the current weather for a place. Returns temperature in celsius,
    wind speed in m/s, humidity and weather conditions.
    """
    if not WEATHER_API_KEY:
        raise ValueError("WEATHER_API_KEY not found in .env!")
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": place, "appid": WEATHER_API_KEY, "units": "metric"}
    response = requests.get(url=url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "condition": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
    }


@tool
def stock_price_tool(symbol: str) -> dict:
    """
    Fetch the latest stock price for a given symbol (e.g. 'AAPL', 'TSLA') using Alpha Vantage.
    """
    if not ALPHA_VANTAGE_API_KEY:
        raise ValueError("ALPHA_VANTAGE_API_KEY not found in .env!")
    url = "https://www.alphavantage.co/query"
    params = {"function": "GLOBAL_QUOTE", "symbol": symbol, "apikey": ALPHA_VANTAGE_API_KEY}
    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()
    return r.json()


ddg = DuckDuckGoSearchRun(region="us-en")


@tool
def web_search_tool(query: str) -> str:
    """Search the web for information."""
    try:
        return ddg.invoke(query)
    except Exception as e:
        return f"Web search failed temporarily: {type(e).__name__}. Please try again."


@tool
def rag_tool(query : str, config : RunnableConfig)->dict:
    
    """ 
    This RAG tool uses retriever to retrieve the context from the uploaded documents in order to answer the query of the user. This tool returns the context,  metadata, filename and query.
    """
    thread_id = str(config["configurable"]["thread_id"])
    retriever = _get_retriever(thread_id)
    if retriever is None:
        return{"error" : "No document provided in order to answer this query", "query" : query}
    
    result = retriever.invoke(query)
    
    context = [doc.page_content for doc in result]
    metadata = [doc.metadata for doc in result]
    
    return{
        "query" : query,
        "context" : context,
        "metadata" : metadata,
        "source_file" : _THREAD_METADATA.get(str(thread_id), {}).get("filename"),
    }
        


# ----------------------------- One shared event loop -----------------------------
# Streamlit isn't async, so we need a way to run async code from it.
# asyncio.run() would create a NEW event loop each time and close it afterwards, but
# ChatOpenAI keeps an async HTTP client tied to the first loop -> the 2nd message fails
# with "RuntimeError: Event loop is closed". So we create ONE loop and reuse it forever.

_loop = asyncio.new_event_loop()
_lock = threading.Lock()   # one async job at a time on the shared loop


def run_async(coro):
    """Run an async function from normal (sync) code, always on the same event loop."""
    with _lock:
        return _loop.run_until_complete(coro)


# ----------------------------- MCP: PPA Run Logger -----------------------------

mcp_client = MultiServerMCPClient(
    {
        "ppa_logger": {
            "transport": "http",
            "url": os.getenv("PPA_MCP_URL", "https://olympic-fuchsia-sole.fastmcp.app/mcp"),
        }
    }
)

try:
    # MCP tools are async, and so is our graph now -> no sync wrapper needed
    mcp_tools = run_async(mcp_client.get_tools())
    print("[MCP] Loaded tools:", [t.name for t in mcp_tools])
except Exception as e:
    print("[MCP] Could not load tools:", e)
    mcp_tools = []   # chatbot still works with its local tools


# ----------------------------- LLM + tools -----------------------------

tools = [weather_tool, stock_price_tool, web_search_tool, rag_tool] + mcp_tools
llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = """You are a helpful assistant with access to weather, stock market and web search tools,
plus a PPA Run Logger for chip design runs (tools: log_run, list_runs, best_run, compare_runs, delete_run).

Formatting:
- When answering from tool output, present it in a clean, readable format (markdown tables or bullet points).
  Never paste raw JSON.

PPA Run Logger rules:
- Units: WNS/TNS in ns (negative = timing violation), area in um^2, power in mW, frequency in MHz.
- "Timing met" means WNS >= 0.
- Never guess run IDs. If the user refers to runs vaguely, call list_runs first.
- If the user wants to log a run but a required value is missing, ask for it instead of inventing it.
- Deleting is a two-step process: first call delete_run with confirm=false, show the user exactly which runs
  will be deleted, and call delete_run again with confirm=true ONLY after the user explicitly agrees.
"""


def fix_unanswered_tool_calls(messages: list) -> list:
    """If a previous turn crashed after the LLM asked for a tool but before the tool answered,
    OpenAI rejects the whole history (error 400). Add a placeholder answer for such tool calls."""
    answered = {m.tool_call_id for m in messages if isinstance(m, ToolMessage)}
    fixed = []
    for m in messages:
        fixed.append(m)
        if isinstance(m, AIMessage):
            for tc in m.tool_calls:
                if tc["id"] not in answered:
                    fixed.append(ToolMessage(content="This tool call was interrupted and has no result.",
                                             tool_call_id=tc["id"]))
    return fixed


async def invoke_chatbot(state: ChatBot):
    messages = [SystemMessage(SYSTEM_PROMPT), *fix_unanswered_tool_calls(state["messages"])]
    response = await llm_with_tools.ainvoke(messages)
    return {"messages": [response]}


# ----------------------------- Graph (compiled per request) -----------------------------

graph = StateGraph(ChatBot)
graph.add_node("chatbot", invoke_chatbot)
graph.add_node("tools", ToolNode(tools, handle_tool_errors=True))
graph.add_edge(START, "chatbot")
graph.add_conditional_edges("chatbot", tools_condition)
graph.add_edge("tools", "chatbot")

# Each function below opens its own chatbot.db connection with
# `async with AsyncSqliteSaver.from_conn_string(...)` and closes it when done.
# Compiling the graph each time is cheap.


async def stream_reply(user_input: str, config: dict):
    """Async generator: yields the assistant's text tokens for one user message."""
    async with AsyncSqliteSaver.from_conn_string(DB_PATH) as checkpointer:
        wf = graph.compile(checkpointer=checkpointer)
        async for chunk, metadata in wf.astream(
            {"messages": [("user", user_input)]},
            config=config,
            stream_mode="messages",
        ):
            # Only the assistant's text, not raw tool output from the "tools" node
            if metadata.get("langgraph_node") == "chatbot" and chunk.type in ("ai", "AIMessageChunk") and chunk.content:
                yield chunk.content


async def load_conv(thread_id: str) -> list:
    async with AsyncSqliteSaver.from_conn_string(DB_PATH) as checkpointer:
        wf = graph.compile(checkpointer=checkpointer)
        state = await wf.aget_state(config={"configurable": {"thread_id": thread_id}})
        return state.values.get("messages", [])


async def get_existing_threads() -> list[str]:
    async with AsyncSqliteSaver.from_conn_string(DB_PATH) as checkpointer:
        threads = set()
        async for cp in checkpointer.alist(None):
            threads.add(cp.config["configurable"]["thread_id"])
        return list(threads)


async def delete_chat(thread_id: str) -> None:
    async with AsyncSqliteSaver.from_conn_string(DB_PATH) as checkpointer:
        await checkpointer.adelete_thread(str(thread_id))