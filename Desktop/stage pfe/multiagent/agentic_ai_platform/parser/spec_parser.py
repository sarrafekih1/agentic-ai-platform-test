import yaml
from parser.models import SystemSpec

def load_spec(path: str) -> SystemSpec:
    # 1️⃣ Lecture YAML
    with open(path, "r") as f:
        raw_yaml = f.read()
    print("\n========== 1️⃣ YAML brut ==========")
    print(raw_yaml)

    # 2️⃣ YAML → dict Python
    data = yaml.safe_load(raw_yaml)
    print("\n========== 2️⃣ YAML → dict Python ==========")
    print(data)
    print("Type :", type(data))

    # 3️⃣ Validation Pydantic
    try:
        spec = SystemSpec(**data)
        print("\n✅ YAML valide selon le contrat Pydantic")
    except Exception as e:
        print("\n❌ Erreur de validation :", e)
        raise e

    # 4️⃣ Objet final
    print("\n========== 3️⃣ Objet Pydantic final ==========")
    print(spec)
    print("Type :", type(spec))

    return spec

if __name__ == "__main__":
    spec = load_spec("specs/multi_agent.yaml")
    print("\n========== Infos des agents ==========")
    for agent in spec.agents:
        print(f"Agent ID: {agent.id}, Role: {agent.role}, Model: {agent.model.name}")
