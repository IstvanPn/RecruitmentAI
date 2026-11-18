
from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = BASE_DIR / "config"

CONFIG_FILES = [
    "agents.yaml",
    "company.yaml",
    "departments.yaml",
    "guardrails.yaml",
    "recruitment_rules.yaml",
    "scheduling.yaml",
]


def load_config(filename):
    path = CONFIG_DIR / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {path}"
        )

    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    if not isinstance(data, dict):
        raise ValueError(
            f"{filename} must contain a YAML dictionary."
        )

    return data


def load_all_configs():
    return {
        filename.removesuffix(".yaml"): load_config(filename)
        for filename in CONFIG_FILES
    }
