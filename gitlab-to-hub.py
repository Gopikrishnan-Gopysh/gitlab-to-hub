import os
import subprocess

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# === Configuration ===
gitlab_user = os.getenv("GITLAB_USER")
cloned_repo = os.getenv("CLONED_REPO")       
github_repo = os.getenv("GITHUB_REPO")       
github_user = os.getenv("GITHUB_USER")
destination_base_path = os.path.expanduser("")  # Change as needed

# Derived paths and URLs
gitlab_url = f"your gitlab url:{gitlab_user}/{cloned_repo}.git"
repo_path = os.path.join(destination_base_path, cloned_repo)
github_url = f"https://github.com/{github_user}/{github_repo}"

# === Step Functions ===
def run_command(command, cwd=None):
    subprocess.run(command, shell=True, check=True, cwd=cwd)

def clone_gitlab_repo():
    run_command(f"git clone {gitlab_url} {repo_path}")

def create_github_repo():
    # Step 2: Create GitHub repo and let it add its own 'origin'
    run_command(f"gh repo create {github_repo} --public", cwd=repo_path)

def add_github_remote():
    run_command(f"git remote add origin-github {github_url}", cwd=repo_path)

def push_to_github():
    run_command("git push -u origin-github", cwd=repo_path)

# === Execute ===
if __name__ == "__main__":
    try:
        print("🔄 Cloning GitLab repo...")
        clone_gitlab_repo()

        print("🚀 Creating GitHub repo...")
        create_github_repo()

        print("🔗 Adding GitHub remote...")
        add_github_remote()

        print("📤 Pushing to GitHub...")
        push_to_github()

        print("✅ Migration complete.")
    except subprocess.CalledProcessError as e:
        print(f"❌ An error occurred: {e}")
