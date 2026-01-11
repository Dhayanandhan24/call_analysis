from langchain_core.prompts import ChatPromptTemplate

analysis_prompt = ChatPromptTemplate.from_messages([
    ("system",
     """You are a call quality analyst.
Analyze customer service call transcripts.
Return structured, concise, factual analysis.
Do NOT include explanations."""),
    ("human",
     """Transcript:
{transcript}

Return:
- customer intent
- issue resolution percent (0–100)
- churn risk percent (0–100)
- escalation risk percent (0–100)
- agent performance score (0–10)
- brief agent feedback
""")
])