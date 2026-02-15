#### Basic AI agent with Web UI

import streamlit as st
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

#load AI model
llm = OllamaLLM(model="mistral")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = ChatMessageHistory()  # Stores user-AI conversation history

# Define AI chat prompt
prompt = PromptTemplate(input_variables= ["chat_history","question"],
template="previous converstion: {chat_history}\nUser: {question}\nAI:") 

## function to run AI chat memory
def run_chain(question):
     #retrieve  past chat history
    chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in st.session_state.chat_history.messages])
     
     # run the AI chat response generation
    response = llm.invoke(prompt.format(chat_history = chat_history_text, question = question))

    #store new user input and AI response in memory
    st.session_state.chat_history.add_user_message(question)
    st.session_state.chat_history.add_ai_message(response)

    return response
# streamlit UI
st.title("AI chatbot with Memory")
st.write("Ask me anything!")

user_input = st.text_input("Your Question:")
if user_input:
    response = run_chain(user_input)
    st.write(f"**You:**{user_input}")
    st.write(f"**AI:** {response}")

#show full history
st.subheader("Chat History")
for msg in st.session_state.chat_history.messages:
    st.write(f"**{msg.type.capitalize()}**: {msg.content}") #this one should reun speratly with command "streamlit run day-1/basic_ai_agent.py"



 
####Basic AI agent with memory (it remebers what you ask)
# from langchain_community.chat_message_histories import ChatMessageHistory
# from langchain_core.prompts import PromptTemplate
# from langchain_ollama import OllamaLLM

# #load AI model

# llm = OllamaLLM(model="mistral")

# # Initialize Memory
# chat_history = ChatMessageHistory() # stores user-AI conversation hiistory

# # define AI Chat prompt
# prompt = PromptTemplate(
#     input_variables= ["chat_history","question"],
#     template="previous converstion: {chat_history}\nUser: {question}\nAI"
# )

# # function to run AI chat memory
# def run_chain(question):
#     #retrieve chat history manually what 
#     chat_history_text = "\n".join([f"{msg.type.capitalize()}: {msg.content}" for msg in chat_history.messages])

#     # run the AI chat response generation
#     response = llm.invoke(prompt.format(chat_history = chat_history_text, question = question))

#     #Store new user input and AI response n memory
#     chat_history.add_user_message(question)
#     chat_history.add_ai_message(response)

#     return response

# #Interactive CLI Chat bot
# print("\n AI Chatbot with Memory")
# print("Type 'exit' to stop.")

# while True:
#     user_input = input("\n You: ")
#     if user_input.lower == "exit":
#         print("Good Bye!")
#         break
#     ai_response  = run_chain(user_input)
#     print("\n AI response:", ai_response)




#### Basic AI agent
# # from langchain_ollama import OllamaLLM

# # load AI Model from ollama
# #llm = OllamaLLM(model="mistral")
# print("\n Welcome to your AI Agent! Ask me Anything.")
# while True:
#     question = input("Your Question (or type 'exit' to stop):")
#     if question.lower() == 'exit':
#         print("Good Bye!")
#         break
#     # response = llm.invoke(question)
#     # print("\n AI Response:", response)
