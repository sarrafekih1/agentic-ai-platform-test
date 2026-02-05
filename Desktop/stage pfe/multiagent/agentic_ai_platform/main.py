from ..parser.spec_parser import load_spec

if __name__ == "__main__":
    spec = load_spec("specs/multi_agent.yaml")
    print("\n========== Récap des agents ==========")
    for agent in spec.agents:
        print(f"Agent ID: {agent.id}, Role: {agent.role}, Model: {agent.model.name}")
