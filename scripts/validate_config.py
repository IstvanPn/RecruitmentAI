
from pathlib import Path
import sys
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"

REQUIRED_FILES = [
    "agents.yaml",
    "company.yaml",
    "departments.yaml",
    "guardrails.yaml",
    "recruitment_rules.yaml",
    "scheduling.yaml",
]


def main():
    errors = []
    loaded = {}

    print("AI RECRUITMENT COMPANY")
    print("CONFIGURATION VALIDATION")
    print("=" * 45)

    for filename in REQUIRED_FILES:
        path = CONFIG_DIR / filename

        try:
            with path.open("r", encoding="utf-8") as file:
                data = yaml.safe_load(file)

            if not isinstance(data, dict):
                raise ValueError("Expected YAML dictionary.")

            loaded[filename] = data
            print(f"PASS: {filename}")

        except Exception as error:
            errors.append(f"{filename}: {error}")
            print(f"FAIL: {filename}: {error}")

    if errors:
        print("\nVALIDATION FAILED")
        for error in errors:
            print(error)
        return 1

    agents = loaded["agents.yaml"].get("agents", [])

    if len(agents) != 6:
        errors.append(
            f"Expected 6 core agents, found {len(agents)}."
        )

    numbers = [agent.get("number") for agent in agents]
    identifiers = [agent.get("id") for agent in agents]

    if sorted(numbers) != [1, 2, 3, 4, 5, 6]:
        errors.append("Agent numbering must be 1 through 6.")

    if len(set(identifiers)) != len(identifiers):
        errors.append("Duplicate agent identifiers found.")

    if any(
        not agent.get("name")
        or not agent.get("primary_responsibility")
        for agent in agents
    ):
        errors.append("An agent is missing required information.")

    if errors:
        print("\nVALIDATION FAILED")
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print("\nPASS: Six-agent architecture confirmed.")
    print("PASS: All required configuration files loaded.")
    print("\nCONFIGURATION VALIDATION SUCCESSFUL.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
