import sys
import os
from typing import Optional


def get_virtual_env() -> Optional[str]:
    return os.environ.get("VIRTUAL_ENV")


def print_environment_info() -> None:
    venv_path = get_virtual_env()
    python_path = sys.executable

    if venv_path:
        env_name = os.path.basename(venv_path)
        print("Inside the Construct")
        print("MATRIX STATUS: Welcome to the construct")
        print(f"Current Python: {python_path}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {venv_path}")
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting the global system.")
        python_version = (
            f"python{sys.version_info.major}."
            f"{sys.version_info.minor}"
            )
        site_packages = os.path.join(
            venv_path,
            "lib",
            python_version,
            "site-packages",
            )
        print("Package installation path:")
        print(site_packages)
    else:
        print("\nMATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {python_path}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print(r"matrix_env\Scripts\activate # On Windows\n")
        print("Then run this program again.")


if __name__ == "__main__":
    print_environment_info()
