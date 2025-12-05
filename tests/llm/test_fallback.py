import pytest
from utils.llm_helper import LLMAssistant

@pytest.mark.llm
def test_llm_unknown_question_fallback():
    llm = LLMAssistant()

    response = llm.ask("Explain quantum teleportation in your store.")
    
    assert "not sure" in response.lower()
