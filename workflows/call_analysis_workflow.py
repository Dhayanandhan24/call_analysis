from response_models.model_provider import CallAnalysis
from llms.llm_provider import gpt_5_mini_llm
from prompts.prompt_provider import analysis_prompt
from workflow_states.state_provider import CallAnalysisState
from langgraph.graph import StateGraph, END


call_analyzer_chain = analysis_prompt | gpt_5_mini_llm.with_structured_output(CallAnalysis)

def analyze_call(state: CallAnalysisState) -> CallAnalysisState:
    # print(f"==>> state: {state}")
    result = call_analyzer_chain.invoke({"transcript": state["transcript"]})
    print(f"==>> result: {result}")
    return {
        "transcript": state["transcript"],
        "analysis": result
    }


graph = StateGraph(CallAnalysisState)

graph.add_node("analyze_call", analyze_call)
graph.set_entry_point("analyze_call")
graph.add_edge("analyze_call", END)

call_analysis_graph = graph.compile()


transcript1 = """
Agent: Thank you for calling support. How can I help?
Customer: My internet has been down for two days and no one fixed it.
Agent: I apologize. Let me reset your connection remotely.
Customer: This keeps happening. I may switch providers.
Agent: Sorry for that. It will work now. Please check.
"""

def get_call_transcript_analysis(transcript):
    
    result = call_analysis_graph.invoke({
        "transcript": transcript
    })
    # result = transcript
    # print(result)
    return result


