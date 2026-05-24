import streamlit as st
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import tempfile
import os
import logging
from dotenv import load_dotenv

load_dotenv()

# -----------------------------------
# CONFIG
# -----------------------------------

logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

# STATE


class BreakupState(TypedDict):
    user_input: str
    therapist_response: str
    closure_response: str
    recovery_response: str
    honesty_response: str


# GEMINI MODEL


llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3-flash-preview"),
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)


def _normalize_response_content(content):
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                text = item.get("text") or item.get("content") or ""
                if text:
                    parts.append(text)
        return "\n".join(parts).strip()
    if content is None:
        return ""
    return str(content).strip()

# THERAPIST NODE


def therapist_node(state: BreakupState):

    prompt = f"""
    You are a caring emotional therapist.

    User breakup story:
    {state['user_input']}

    Give a natural human response.
    Keep the output clean plain text.

    Include:
    - emotional support
    - comfort
    - encouragement
    - add some emojis

    Do NOT use:
    - markdown
    - bullet points
    - emojis
    - headings
    """

    response = llm.invoke(prompt)

    state["therapist_response"] = _normalize_response_content(response.content)

    return state


# CLOSURE NODE


def closure_node(state: BreakupState):

    prompt = f"""
    Help the user emotionally move on from this breakup.

    Story:
    {state['user_input']}

    Write clean natural text only.

    Do NOT use:
    - markdown
    - headings
    - bullet points
    """

    response = llm.invoke(prompt)

    state["closure_response"] = _normalize_response_content(response.content)

    return state

# RECOVERY NODE


def recovery_node(state: BreakupState):

    prompt = f"""
    Create a realistic emotional recovery plan.

    Situation:
    {state['user_input']}

    Write like a human conversation.

    Keep it simple and clean.

    Do NOT use:
    - markdown
    - bullets
    - headings
    - emojis
    """

    response = llm.invoke(prompt)

    state["recovery_response"] = _normalize_response_content(response.content)

    return state


# HONESTY NODE

def honesty_node(state: BreakupState):

    prompt = f"""
    Give honest but constructive advice.

    Situation:
    {state['user_input']}

    Keep the response realistic and natural.

    Do NOT use:
    - markdown
    - headings
    - bullet points
    - emojis
    """

    response = llm.invoke(prompt)

    state["honesty_response"] = _normalize_response_content(response.content)

    return state


# LANGGRAPH


def create_graph():

    workflow = StateGraph(BreakupState)

    workflow.add_node("Therapist", therapist_node)
    workflow.add_node("Closure", closure_node)
    workflow.add_node("Recovery", recovery_node)
    workflow.add_node("Honesty", honesty_node)

    workflow.set_entry_point("Therapist")

    workflow.add_edge("Therapist", "Closure")
    workflow.add_edge("Closure", "Recovery")
    workflow.add_edge("Recovery", "Honesty")
    workflow.add_edge("Honesty", END)

    return workflow.compile()

# STREAMLIT UI


st.set_page_config(
    page_title="Breakup Recovery",
    layout="centered"
)

st.title("Breakup Recovery Assistant")

user_input = st.text_area(
    "Tell your story",
    height=250
)

# RUN


if st.button("Generate Response"):

    if not user_input.strip():
        st.warning("Please enter your story")

    else:

        graph = create_graph()

        initial_state = {
            "user_input": user_input,
            "therapist_response": "",
            "closure_response": "",
            "recovery_response": "",
            "honesty_response": ""
        }

        with st.spinner("Generating response..."):

            final_state = graph.invoke(initial_state)

        st.subheader("Emotional Support")
        st.write(final_state["therapist_response"])
        st.subheader("Closure")
        st.write(final_state["closure_response"])
        st.subheader("Recovery")
        st.write(final_state["recovery_response"])
        st.subheader("Honest Advice")
        st.write(final_state["honesty_response"])