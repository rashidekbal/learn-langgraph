from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek
load_dotenv()


llm = ChatDeepSeek(
    model="deepseek-chat",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)
messages=[]
while True:
    userinput=input("you: ")
    messages.append(("user",userinput))
    response=llm.invoke(messages)
    messages.append(("assistant",response.content))
    print("ai:" , response.content)



