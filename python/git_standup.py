import subprocess
from pathlib import Path

def find_git_repos(root_path):
    if not root_path.exists() or not root_path.is_dir(): 
        raise FileNotFoundError(f"Folder not found: {root_path}")
    
    repos = []
    
    for child in root_path.iterdir():
        if child.is_dir() and (child / ".git").exists():
            repos.append(child)
            
    return sorted(repos)


def format_header(repo_name, count):
    if count <= 0:
        return f"{repo_name}: No commits found"
    label = "commit" if count == 1 else "commits"
    return f"{repo_name}: {count} {label}"

    
def get_recent_commits(repo_path, days=1):
    result = subprocess.run(
        ["git", "-C", str(repo_path), "log", f"--since={days} days ago", "--oneline"],
        capture_output=True,
        text=True,
        check=False,    
    )
    if result.returncode != 0 or not result.stdout.strip():
        return[]
    return result.stdout.strip().splitlines()


if __name__ == "__main__":
    sample_path = Path("..")
    repos = find_git_repos(sample_path)
    print("Found:", repos)

    if repos:
        first_repo = repos[3]
        commits = get_recent_commits(first_repo, days=2)
        print(f"Recent commits in {first_repo.name}:", commits)

    
    
    
    
    
    
    
    
