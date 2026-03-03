from openai import OpenAI
from dotenv import load_dotenv
from tavily.tavily import TavilyClient
import os

load_dotenv()

oa_client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"),base_url="https://openrouter.ai/api/v1")

tav_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY")
                          
                          )