from functools import lru_cache

from langgraph.prebuilt import create_react_agent

from .llm import conversation_model, fallback_model
from .prompts import ASSISTANT_PROMPT
from .tools import ALL_TOOLS


@lru_cache(maxsize=1)
def get_agent():
    primary=conversation_model()
    fallback=fallback_model()
    if fallback:
        try: primary=primary.with_fallbacks([fallback])
        except Exception: pass
    return create_react_agent(primary,tools=ALL_TOOLS,prompt=ASSISTANT_PROMPT)
