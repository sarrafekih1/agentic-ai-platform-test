import pytest
from parser.spec_parser import load_spec
from parser.models import SystemSpec

def test_load_spec():
    spec: SystemSpec = load_spec("specs/multi_agent.yaml")
    assert spec.version == "1.0"
    assert len(spec.agents) == 2
    assert spec.agents[0].id == "anomaly_detector"
    assert spec.agents[1].model.name == "gpt-4-turbo"
