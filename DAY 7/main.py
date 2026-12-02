from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
from tools import get_weather

load_dotenv()

# Create the LLM
llm = ChatGroq(model="openai/gpt-oss-120b")

# Connect the weather tool to the LLM
llm_with_tools = llm.bind_tools([get_weather])

# Get the user question
question = input("You: ")

messages = [HumanMessage(content=question)]

# Ask the LLM
response = llm_with_tools.invoke(messages)

print("------------")
print(response.tool_calls)
print("------------")
# Check whether the LLM wants to use a tool
if response.tool_calls:

    # Store the LLM's tool request
    messages.append(response)

    for tool_call in response.tool_calls:

        # Execute the weather tool
        weather_result = get_weather.invoke(tool_call)

        # Store the weather information
        messages.append(weather_result)

    # Generate the final answer using weather data
    response = llm.invoke(messages)

# Display the final answer
print("AI:", response.content)