
from pathlib import Path
import yaml
import sys

CONFIG_DIR = Path("migration/architecture_v1_1/config")

def validate_yaml_files():
    files = sorted(CONFIG_DIR.glob("*.yaml"))

    if not files:
        print("ERROR: No YAML files found.")
        sys.exit(1)

    failed = False

    for file in files:
        print(f"\nChecking: {file.name}")

        try:
            with file.open("r", encoding="utf-8") as f:
                data = yaml.safe_load(f)

            if not isinstance(data, dict):
                raise ValueError("Expected a YAML dictionary at the root.")

            print("  PASS: Valid YAML")
        except Exception as error:
            failed = True
            print(f"  FAIL: {error}")

    if failed:
        print("\nValidation failed. Fix the errors before continuing.")
        sys.exit(1)

    print("\nAll YAML files passed syntax validation.")

if __name__ == "__main__":
    validate_yaml_files()
