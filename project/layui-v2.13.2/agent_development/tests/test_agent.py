import pytest
from core.agent import BaseAgent

@pytest.fixture
def agent():
    return BaseAgent(name="Test Agent")

def test_agent_initialization(agent):
    assert agent.name == "Test Agent"
    assert agent.memory == []

def test_agent_memory(agent):
    agent.add_memory({"test": "data"})
    assert len(agent.memory) == 1
    assert agent.memory[0]["test"] == "data"

def test_agent_info(agent):
    info = agent.get_info()
    assert "name" in info
    assert "version" in info
    assert "memory_count" in info