import os
from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
import google.generativeai as genai

# 這行程式碼會讀取 .env 檔案，並將裡面的變數載入到當前的環境中
load_dotenv()

# gemini_llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-pro",
#     verbose=True,
#     temperature=1,
#      # 從環境變數讀取金鑰
# )

google_api_key=os.getenv("GEMINI_API_KEY")
genai.configure(api_key=google_api_key)
model = genai.GenerativeModel("gemini-2.5-pro")

user_question = ("請解釋一下什麼是量子糾纏，用一個簡單的比喻說明。")
response = model.generate_content(user_question)

print(response.text)

