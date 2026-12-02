from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")
 
#-------------------------- Directly passing messages------------------------------------------

# messages = [
#     SystemMessage(content="You are a DSA assistant."),
#     SystemMessage(content="Answer the question less than 100 words"),   
#     HumanMessage(content="what is a decorator?")
# ]


#-----------------------------------with prompt-------------------------------------------------
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert in {subject}"),
#     ("human", "{question}"),
#     ("system", "Answer the question in less than 100 words")
# ])
# message = prompt.invoke(
#     {
#         "subject": "data structures and algorithms",
#         "question": "what is a binary search tree?"
#     }
# )

# -------------------------------------- with history -------------------------------------------

history =[
    SystemMessage(content="You are a DSA assistant.")
]

while(True):
    query = input("You: ")

    if query.lower() == "exit":
        break

    history.append(HumanMessage(content=query))
    response = llm.invoke(history)
    history.append(AIMessage(content=response.content))
    print(f"Assistant: {response.content}")

