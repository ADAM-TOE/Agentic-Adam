import os
from dotenv import load_dotenv
from azure.identity import AzureCLICredential, get_bearer_token_provider
from langchain_openai import AzureChatOpenAI

load_dotenv()

token_provider = get_bearer_token_provider(
    AzureCLICredential(),
    "https://cognitiveservices.azure.com/.default"
)

llm = AzureChatOpenAI(
    azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
    azure_ad_token_provider=token_provider,
)


response = llm.invoke("What is the capital of France?")
print(response.content)