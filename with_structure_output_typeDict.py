from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

model = ChatOpenAI()

#schema for structured output

class Review(TypeDict):
    summary:str
    sentiment:str

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""the hardware is great but the software feels bloated there are too many pre installed apps that I can't remove also the UI looks outdated compared to other brands hoping for a software updated to fix this""")

print(type(result))

print(result)


