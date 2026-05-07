import os
from collections import UserString
from telegram.ext import ApplicationBuilder, MessageHandler, filters
from langchain_openai import ChatOpenAI
from browser_use import Agent, Browser

# This class acts as a string AND an object simultaneously
class NemotronProxy(UserString):
    def __init__(self, model, model_name):
        super().__init__(model_name)
        self.__dict__['model'] = model
        self.__dict__['provider'] = "openai"
        self.__dict__['model_name'] = model_name

    def __getattr__(self, name):
        # Redirect all LLM calls to the real LangChain model
        return getattr(self.model, name)

    async def ainvoke(self, *args, **kwargs):
        return await self.model.ainvoke(*args, **kwargs)

# 1. Setup
nv_key = os.getenv("NVIDIA_API_KEY")
os.environ["OPENAI_API_KEY"] = nv_key if nv_key else "dummy"

raw_llm = ChatOpenAI(
    model="nvidia/llama-3.1-nemotron-70b-instruct",
    api_key=nv_key,
    base_url="https://integrate.api.nvidia.com/v1"
)

# Initialize the proxy with the model and its name
llm = NemotronProxy(raw_llm, "nvidia/llama-3.1-nemotron-70b-instruct")

# 2. Browser
browser = Browser(headless=False)

async def handle_message(update, context):
    try:
        # We pass the Proxy here. 
        # If Agent calls llm.lower(), it hits UserString.
        # If Agent calls llm.ainvoke(), it hits our override.
        agent = Agent(task=update.message.text, llm=llm, browser=browser)
        result = await agent.run()
        await update.message.reply_text(f"Done: {result}")
    except Exception as e:
        print(f"CRASH LOG: {e}")
        await update.message.reply_text(f"Crash: {e}")

if __name__ == "__main__":
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    app = ApplicationBuilder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    print("NemoClaw: Standing by...")
    app.run_polling()