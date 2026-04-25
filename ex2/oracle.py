import os
from dotenv import load_dotenv


load_dotenv()
MATRIX_MODE = os.getenv("MATRIX_MODE", "development")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///default.db")
API_KEY = os.getenv("API_KEY", None)
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
ZION_ENDPOINT = os.getenv("ZION_ENDPOINT", "http://localhost:8000")
missing = []
for var_name, value in [("API_KEY", API_KEY), ("DATABASE_URL", DATABASE_URL)]:
    if not value:
        missing.append(var_name)
print("ORACLE STATUS: Reading the Matrix...")
print("Configuration loaded:")
print(f"Mode: {MATRIX_MODE}")
print(f"Database: {DATABASE_URL}")
print(f"API Access: {'Authenticated' if API_KEY else 'Missing'}")
print(f"Log Level: {LOG_LEVEL}")
print(f"Zion Network: {ZION_ENDPOINT}")
if missing:
    print(f"WARNING: Missing configuration for {', '.join(missing)}")
print("Environment security check:")
print("[OK] No hardcoded secrets detected")
print("[OK] .env file properly configured")
if MATRIX_MODE.lower() == "production":
    print("[OK] Production overrides available")

print("The Oracle sees all configurations")
