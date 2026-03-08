import os
import subprocess
import sys

project_dir = sys.argv[1]

os.chdir(project_dir)

account = os.environ["SNOWFLAKE_ACCOUNT"]
user = os.environ["SNOWFLAKE_USER"]
role = os.environ["SNOWFLAKE_ROLE"]
warehouse = os.environ["SNOWFLAKE_WAREHOUSE"]
database = os.environ["SNOWFLAKE_DATABASE"]

print("Deploying to Snowflake account:", account)

# Build snowpark project
subprocess.run(["snow", "snowpark", "build"], check=True)

# Deploy project
subprocess.run([
    "snow", "snowpark", "deploy",
    "--replace",
    "--temporary-connection",
    "--account", account,
    "--user", user,
    "--role", role,
    "--warehouse", warehouse,
    "--database", database
], check=True)

print("Deployment complete")