# import streamlit as st 
# from langchain_core.messages import HumanMessage, AIMessage
# from chatbot_backend_sqlite import wf, get_existing_threads, delete_chat
# import uuid
# from dotenv import load_dotenv
# load_dotenv()
# import os

# os.environ['LANGCHAIN_PROJECT'] = "chatbot"

# print("API key loaded:", bool(os.getenv("LANGSMITH_API_KEY")))
# print("Endpoint:", os.getenv("LANGSMITH_ENDPOINT"))
# print("Tracing:", os.getenv("LANGSMITH_TRACING"))
# print("Project:", os.getenv("LANGCHAIN_PROJECT"))



# def gen_thread_id():
#     thread_id = uuid.uuid4()
#     return thread_id

# def reset_chat():
#     thread_id = gen_thread_id()
#     st.session_state['thread_id'] = thread_id
#     add_thread_id(thread_id)
#     st.session_state['message_hist'] = []

# def add_thread_id(thread_id):
#     if thread_id not in st.session_state['chat_threads']:
#         st.session_state['chat_threads'].append(thread_id)

# def load_conv(thread_id):
#     state =  wf.get_state(config={'configurable': {'thread_id' : thread_id}})
#     return state.values.get('messages', [])

# def stream_ai_text(user_input, config):
#     """Yield only the assistant's text tokens.

#     stream_mode='messages' also emits ToolMessages from the "tools" node (raw JSON from
#     weather/stock/MCP tools). Keeping only AI messages from the "chatbot" node keeps
#     raw tool output out of the chat bubble.
#     """
#     for chunk, metadata in wf.stream(
#         {"messages" : [HumanMessage(content=user_input)]},
#         config=config,
#         stream_mode="messages",
#     ):
#         if (
#             isinstance(chunk, AIMessage) and metadata.get("lanngraph_node") == "chatbot" and chunk.content     
#         ):
#             yield chunk.content 


# if 'thread_id' not in st.session_state:
#     st.session_state['thread_id'] = gen_thread_id()

# if 'message_hist'  not in st.session_state:
#     st.session_state['message_hist'] = []

# if 'chat_threads' not in st.session_state:
#     st.session_state['chat_threads'] = get_existing_threads()

# if 'chat_name' not in st.session_state:
#     st.session_state['chat_name'] = {}

# add_thread_id(st.session_state['thread_id'])

# # ******************************* Sidebar ***********************************

# st.sidebar.title('LG Chatbot')
# if st.sidebar.button('New Chat'):
#     reset_chat()

# st.sidebar.header('My Chats')

# for thread_id in st.session_state['chat_threads'][::-1]:
#     if thread_id not in st.session_state['chat_name']:
#         message = load_conv(thread_id)
#         for msg in message:
#             if isinstance(msg, HumanMessage):
#                 st.session_state['chat_name'] [thread_id] = msg.content[:30]
#                 break
    
#     chat_name = st.session_state['chat_name'].get(thread_id, str(thread_id))
#     col1,col2 = st.sidebar.columns([5,1])
#     if col1.button(chat_name, key = f"chat_{thread_id}", use_container_width=True):
#         st.session_state['thread_id'] = thread_id
#         message = load_conv(thread_id) 
#         temp_mess = []
#         for msg in message:
#             if isinstance(msg, HumanMessage):
#                 role = 'user'
#             elif isinstance(msg, AIMessage) and msg.content: 
#                 role = 'assistant'
#             else : 
#                 continue
#             temp_mess.append({'role' : role, 'content' : msg.content})    
#         st.session_state['message_hist'] = temp_mess
    
#     if col2.button(":material/delete:", key= f"delete_{thread_id}"):
#         delete_chat(thread_id)
        
#         st.session_state['chat_threads'].remove(thread_id)
#         st.session_state['chat_name'].pop(thread_id, None)
#         st.rerun()

# for message in st.session_state['message_hist']:
#     with st.chat_message(message['role']):
#         st.text(message['content'])


# user_input = st.chat_input('type here...')

# if user_input:
    
#     thread_id = st.session_state['thread_id']
    
#     if thread_id not in st.session_state['chat_name']:
#         st.session_state['chat_name'][thread_id] = user_input[:30]
    
#     st.session_state['message_hist'].append({'role' : 'user', 'content' : user_input})
    
#     with st.chat_message('user'):
#         st.text(user_input)
    
#     CONFIG = {'configurable': {'thread_id' : st.session_state['thread_id']},
#               'metadata' : {'thread_id' : st.session_state['thread_id']},
#               'run_name' : "chat_run",
#               }
    
#     # with st.chat_message('assistant'):
#     #     ai_message = st.write_stream(
#     #         message_chunk.content for message_chunk, metadata in wf.stream(
#     #             {'messages' : [HumanMessage(content= user_input)]}, 
#     #             config= CONFIG,
#     #             stream_mode='messages'
#     #         )
#     #     )
    
#     with st.chat_message("assistant"):
#         try:
#             ai_message = st.write_stream(stream_ai_text(user_input, CONFIG))
#         except Exception as e:
#             ai_message = f"Something went wrong: {type(e).__name__}: {e}"
#             st.error(ai_message)
    
#     st.session_state['message_hist'].append({'role' : 'assistant', 'content' : ai_message})

# import asyncio
# import os
# import uuid

# import streamlit as st
# from dotenv import load_dotenv
# from langchain_core.messages import HumanMessage, AIMessage

# load_dotenv()
# os.environ["LANGCHAIN_PROJECT"] = "chatbot"

# from chatbot_backend_sqlite import stream_reply, load_conv, get_existing_threads, delete_chat


# # ******************************* Helpers ***********************************

# def gen_thread_id():
#     # str, so it matches the thread IDs loaded back from chatbot.db
#     return str(uuid.uuid4())


# def reset_chat():
#     thread_id = gen_thread_id()
#     st.session_state["thread_id"] = thread_id
#     add_thread_id(thread_id)
#     st.session_state["message_hist"] = []


# def add_thread_id(thread_id):
#     if thread_id not in st.session_state["chat_threads"]:
#         st.session_state["chat_threads"].append(thread_id)


# async def show_reply(user_input: str, config: dict) -> str:
#     """Stream the assistant's reply token by token into the chat bubble."""
#     placeholder = st.empty()
#     text = ""
#     async for token in stream_reply(user_input, config):
#         text += token
#         placeholder.markdown(text + "▌")   # cursor while streaming
#     placeholder.markdown(text)
#     return text


# # ******************************* Session state ***********************************
# # Streamlit itself is not async, so every async backend call is run with asyncio.run(...)

# if "thread_id" not in st.session_state:
#     st.session_state["thread_id"] = gen_thread_id()

# if "message_hist" not in st.session_state:
#     st.session_state["message_hist"] = []

# if "chat_threads" not in st.session_state:
#     st.session_state["chat_threads"] = asyncio.run(get_existing_threads())

# if "chat_name" not in st.session_state:
#     st.session_state["chat_name"] = {}

# add_thread_id(st.session_state["thread_id"])

# # ******************************* Sidebar ***********************************

# st.sidebar.title("LG Chatbot")

# if st.sidebar.button("New Chat"):
#     reset_chat()

# st.sidebar.header("My Chats")

# for thread_id in st.session_state["chat_threads"][::-1]:
#     if thread_id not in st.session_state["chat_name"]:
#         for msg in asyncio.run(load_conv(thread_id)):
#             if isinstance(msg, HumanMessage):
#                 st.session_state["chat_name"][thread_id] = msg.content[:30]
#                 break

#     chat_name = st.session_state["chat_name"].get(thread_id, "New chat")
#     col1, col2 = st.sidebar.columns([5, 1])

#     if col1.button(chat_name, key=f"chat_{thread_id}", use_container_width=True):
#         st.session_state["thread_id"] = thread_id
#         temp_mess = []
#         for msg in asyncio.run(load_conv(thread_id)):
#             if isinstance(msg, HumanMessage):
#                 role = "user"
#             elif isinstance(msg, AIMessage) and msg.content:
#                 role = "assistant"
#             else:
#                 continue   # skip tool calls and tool results
#             temp_mess.append({"role": role, "content": msg.content})
#         st.session_state["message_hist"] = temp_mess

#     if col2.button(":material/delete:", key=f"delete_{thread_id}"):
#         asyncio.run(delete_chat(thread_id))
#         st.session_state["chat_threads"].remove(thread_id)
#         st.session_state["chat_name"].pop(thread_id, None)
#         if st.session_state["thread_id"] == thread_id:   # deleted the open chat -> start fresh
#             reset_chat()
#         st.rerun()

# # ******************************* Chat ***********************************

# for message in st.session_state["message_hist"]:
#     with st.chat_message(message["role"]):
#         st.markdown(message["content"])

# user_input = st.chat_input("type here...")

# if user_input:
#     thread_id = st.session_state["thread_id"]

#     if thread_id not in st.session_state["chat_name"]:
#         st.session_state["chat_name"][thread_id] = user_input[:30]

#     st.session_state["message_hist"].append({"role": "user", "content": user_input})

#     with st.chat_message("user"):
#         st.markdown(user_input)

#     CONFIG = {
#         "configurable": {"thread_id": thread_id},
#         "metadata": {"thread_id": thread_id},
#         "run_name": "chat_run",
#     }

#     with st.chat_message("assistant"):
#         try:
#             ai_message = asyncio.run(show_reply(user_input, CONFIG))
#         except Exception as e:
#             ai_message = f"Something went wrong: {type(e).__name__}: {e}"
#             st.exception(e)   # shows the full traceback in the UI

#     st.session_state["message_hist"].append({"role": "assistant", "content": ai_message})


import os
import uuid

import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()
os.environ["LANGCHAIN_PROJECT"] = "chatbot"

from chatbot_backend_sqlite import run_async, stream_reply, load_conv, get_existing_threads, delete_chat, ingest_pdf


# ******************************* Helpers ***********************************

def gen_thread_id():
    # str, so it matches the thread IDs loaded back from chatbot.db
    return str(uuid.uuid4())


def reset_chat():
    thread_id = gen_thread_id()
    st.session_state["thread_id"] = thread_id
    add_thread_id(thread_id)
    st.session_state["message_hist"] = []


def add_thread_id(thread_id):
    if thread_id not in st.session_state["chat_threads"]:
        st.session_state["chat_threads"].append(thread_id)


async def show_reply(user_input: str, config: dict) -> str:
    """Stream the assistant's reply token by token into the chat bubble."""
    placeholder = st.empty()
    text = ""
    async for token in stream_reply(user_input, config):
        text += token
        placeholder.markdown(text + "▌")   # cursor while streaming
    placeholder.markdown(text)
    return text


# ******************************* Session state ***********************************
# Streamlit itself is not async, so every async backend call is run with run_async(...)

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = gen_thread_id()

if "message_hist" not in st.session_state:
    st.session_state["message_hist"] = []

if "chat_threads" not in st.session_state:
    st.session_state["chat_threads"] = run_async(get_existing_threads())

if "chat_name" not in st.session_state:
    st.session_state["chat_name"] = {}
    
if "ingested_docs" not in st.session_state:
    st.session_state["ingested_docs"] = {}

add_thread_id(st.session_state["thread_id"])

thread_key = str(st.session_state["thread_id"])
thread_docs = st.session_state["ingested_docs"].setdefault(thread_key, {})
threads = st.session_state["chat_threads"][::-1]
selected_thread = None

# ******************************* Sidebar ***********************************

st.sidebar.title("LG Chatbot")

if st.sidebar.button("New Chat"):
    reset_chat()

if thread_docs:
    latest_docs = list(thread_docs.values())[-1]
    st.sidebar.success(
        f"Using `{latest_docs.get('filename')}`"
        f"({latest_docs.get('chunks')} chunks from {latest_docs.get('documents')} pages)"
    )
else:
    st.sidebar.info("No PDF indexed yet!")
uploaded_pdf = st.sidebar.file_uploader("Upload a pdf for this chat", type=["pdf"])
if uploaded_pdf:
    if uploaded_pdf.name in thread_docs:
        st.sidebar.info(f"{uploaded_pdf.name} already exists!")
    else:
        with st.sidebar.status("Indexing PDF...", expanded=True) as status_box:
            summary = ingest_pdf(
                uploaded_pdf.getvalue(),
                thread_id=thread_key,
                filename= uploaded_pdf.name,
            )
            thread_docs[uploaded_pdf.name] = summary
            status_box.update(label="PDF Indexed", expanded=False, state="complete")
    

st.sidebar.header("My Chats")

for thread_id in st.session_state["chat_threads"][::-1]:
    if thread_id not in st.session_state["chat_name"]:
        for msg in run_async(load_conv(thread_id)):
            if isinstance(msg, HumanMessage):
                st.session_state["chat_name"][thread_id] = msg.content[:30]
                break

    chat_name = st.session_state["chat_name"].get(thread_id, "New chat")
    col1, col2 = st.sidebar.columns([5, 1])

    if col1.button(chat_name, key=f"chat_{thread_id}", use_container_width=True):
        st.session_state["thread_id"] = thread_id
        temp_mess = []
        for msg in run_async(load_conv(thread_id)):
            if isinstance(msg, HumanMessage):
                role = "user"
            elif isinstance(msg, AIMessage) and msg.content:
                role = "assistant"
            else:
                continue   # skip tool calls and tool results
            temp_mess.append({"role": role, "content": msg.content})
        st.session_state["message_hist"] = temp_mess

    if col2.button(":material/delete:", key=f"delete_{thread_id}"):
        run_async(delete_chat(thread_id))
        st.session_state["chat_threads"].remove(thread_id)
        st.session_state["chat_name"].pop(thread_id, None)
        if st.session_state["thread_id"] == thread_id:   # deleted the open chat -> start fresh
            reset_chat()
        st.rerun()

# ******************************* Chat ***********************************

for message in st.session_state["message_hist"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("type here...")

if user_input:
    thread_id = st.session_state["thread_id"]

    if thread_id not in st.session_state["chat_name"]:
        st.session_state["chat_name"][thread_id] = user_input[:30]

    st.session_state["message_hist"].append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    CONFIG = {
        "configurable": {"thread_id": thread_key},
        "metadata": {"thread_id": thread_key},
        "run_name": "chat_run",
    }

    with st.chat_message("assistant"):
        try:
            ai_message = run_async(show_reply(user_input, CONFIG))
        except Exception as e:
            ai_message = f"Something went wrong: {type(e).__name__}: {e}"
            st.error(ai_message)

    st.session_state["message_hist"].append({"role": "assistant", "content": ai_message})