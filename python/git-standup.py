from pathlib import Path



def find_git_repos(root_path):
    if not root_path.exists() or not root_path.is_dir(): 
        raise FileNotFoundError(f"Folder not found: {root_path}")
    
    repos = []
    
    for child in root_path.iterdir():
        if child.is_dir() and (child / ".git").exists():
            repos.append(child)
            
    return sorted(repos)



if __name__ == "__main__":
    sample_path = Path("..")
    print("Found:", find_git_repos(sample_path))


    
    
    
    
    
    
    
    
