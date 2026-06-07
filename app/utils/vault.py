"""
This provides utility functions for handling secrets using SOPS (Secrets OPerationS).
"""
import subprocess
import yaml

def get_secrets(file_path: str="./app/secrets.yaml") -> dict:
    result = subprocess.run(
        ["sops", "--decrypt", file_path],
        capture_output=True
    )
    return yaml.safe_load(result.stdout)