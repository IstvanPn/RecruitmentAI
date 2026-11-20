
from pathlib import Path
import sys
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"


def load_yaml(path):
    with path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def validate():

    required_files = [
        "agents.yaml",
        "company.yaml",
        "departments.yaml",
        "guardrails.yaml",
        "recruitment_rules.yaml",
        "scheduling.yaml"
    ]

    configurations = {}

    for filename in required_files:

        path = CONFIG_DIR / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Missing configuration: {filename}"
            )

        data = load_yaml(path)

        if not isinstance(data, dict):
            raise ValueError(
                f"{filename} must contain a YAML dictionary."
            )

        configurations[filename] = data

        print(f"PASS: {filename}")

    agents = configurations["agents.yaml"]["agents"]

    if len(agents) != 6:
        raise ValueError(
            f"Expected six core agents, found {len(agents)}."
        )

    numbers = [agent["number"] for agent in agents]

    if sorted(numbers) != [1, 2, 3, 4, 5, 6]:
        raise ValueError("Agent numbering is incorrect.")

    identifiers = [agent["id"] for agent in agents]

    if len(identifiers) != len(set(identifiers)):
        raise ValueError("Duplicate agent identifiers found.")

    print("PASS: Six-agent architecture")

    print("\nAll configuration validations passed.")


if __name__ == "__main__":

    try:
        validate()

    except Exception as error:

        print(f"\nVALIDATION FAILED: {error}")
        sys.exit(1)
