from gen_ai_hub.proxy.core.proxy_clients import get_proxy_client
from gen_ai_hub.proxy.langchain.openai import ChatOpenAI

proxy_client = get_proxy_client("gen-ai-hub")

gpt_5_mini_llm = ChatOpenAI(
    proxy_model_name="gpt-5-mini",
    proxy_client=proxy_client,
    temperature=0
)