import sys
import os
import subprocess

# Get project directory passed from GitHub Actions
directory_path = sys.argv[1]

print("Changing directory to:", directory_path)
os.chdir(directory_path)

# Read environment variables
account = os.getenv("SNOWFLAKE_ACCOUNT")
user = os.getenv("SNOWFLAKE_USER")
role = os.getenv("SNOWFLAKE_ROLE")
warehouse = os.getenv("SNOWFLAKE_WAREHOUSE")
database = os.getenv("SNOWFLAKE_DATABASE")

# Validate required variables
required_vars = {
    "SNOWFLAKE_ACCOUNT": account,
    "SNOWFLAKE_USER": user,
    "SNOWFLAKE_ROLE": role,
    "SNOWFLAKE_WAREHOUSE": warehouse,
    "SNOWFLAKE_DATABASE": database
}

for key, value in required_vars.items():
    if not value:
        raise ValueError(f"Missing required environment variable: {key}")

print("Snowflake account:", account)
print("Snowflake user:", user)
print("Snowflake database:", database)

# Build Snowpark project
print("Building Snowpark project...")
subprocess.run(["snow", "snowpark", "build"], check=True)

# Deploy Snowpark project
print("Deploying Snowpark project...")

deploy_cmd = [
    "snow", "snowpark", "deploy",
    "--replace",
    "--temporary-connection",
    "--account", account,
    "--user", user,
    "--role", role,
    "--warehouse", warehouse,
    "--database", database
]

subprocess.run(deploy_cmd, check=True)

print("Deployment completed successfully.")