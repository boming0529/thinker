import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew
from langchain_community.chat_models.litellm import ChatLiteLLM
from rich.console import Console

# 載入 .env 檔案
load_dotenv()

console = Console()

# --- LLM 的定義 ---
# 明確讀取您在 .env 中設定的變數名稱
# 並將金鑰直接傳遞給模型，避免任何預設名稱的混淆
try:
    llm = ChatLiteLLM(
        # 修正 3：直接使用 litellm 的標準格式 'provider/model_name'
        # 如果您確定 gemini-2.5-pro 可用，請使用 'gemini/gemini-2.5-pro'
        model="gemini/gemini-2.5-pro",
        temperature=0.5,
        # ChatLiteLLM 會自動從環境變數尋找 GEMINI_API_KEY，無需手動傳遞
    )
except Exception as e:
    console.print(f"[bold red]初始化 LLM 時發生錯誤：{e}[/bold red]")
    exit()

# --- Agent 的定義 ---
# 建立一個只負責問答的專家
qa_expert = Agent(
    role="博學的知識問答專家",
    goal="用清晰、簡潔且帶有比喻的方式回答任何問題。",
    backstory="你是一位能夠將複雜概念轉化為易懂解釋的溝通大師。",
    llm=llm, # 將我們定義好的 LLM 物件傳遞給 Agent
    verbose=True
)

# --- Task 的定義 ---
# 將使用者的問題變成一個任務
qa_task = Task(
    description="使用者想知道：'{question}'。請用一個簡單的比喻來解釋它。",
    expected_output="一個包含簡單比喻、易於理解的答案。",
    agent=qa_expert
)

# --- Crew 的定義 ---
# 建立一個只包含一位專家的迷你團隊
qa_crew = Crew(
    agents=[qa_expert],
    tasks=[qa_task],
    verbose=True
)

if __name__ == '__main__':
    user_question = "什麼是量子糾纏？"
    
    console.print("\n[bold yellow]--- 使用 CrewAI 執行單一問答任務 ---[/bold yellow]")
    
    # 使用 kickoff 並傳入 inputs 來動態替換 Task 中的 '{question}'
    result = qa_crew.kickoff(inputs={'question': user_question})
    
    console.print("\n💡 [bold green]CrewAI 專家完成任務後的回答:[/bold green]")
    console.print(result)