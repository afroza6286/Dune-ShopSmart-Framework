import pytest
from utils.llm_helper import LLMAssistant

@pytest.mark.llm
def test_llm_avoids_hallucination():
    llm = LLMAssistant()
    
    response = llm.ask("Do you sell time-travel machines?")
    
    assert "not sure" in response.lower() or "cannot" in response.lower()
