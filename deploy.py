from huggingface_hub import HfApi, create_repo, upload_folder
import os

api = HfApi()
user = api.whoami()["name"]
repo_id = f"{user}/Retail-Product-Assistant"

print(f"Target Repo: {repo_id}")

try:
    create_repo(repo_id=repo_id, repo_type="space", space_sdk="docker", exist_ok=True)
    print(f"Space created/verified: {repo_id}")
    
    # Upload the entire folder
    # We exclude large raw data if necessary, but 18MB CSV is fine.
    # We exclude .git, __pycache__, etc.
    upload_folder(
        repo_id=repo_id,
        folder_path=".",
        repo_type="space",
        ignore_patterns=[".git", "__pycache__", "*.pyc", "test_*.py", "verify_*.py", "fix_env.py", "deploy.py"]
    )
    print("Upload complete!")
    
except Exception as e:
    print(f"Error: {e}")
