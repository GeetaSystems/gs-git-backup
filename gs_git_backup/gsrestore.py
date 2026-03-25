import os
import subprocess

def restore_repo(git_dir, output_dir):
    repo_name = os.path.basename(git_dir).replace(".git", "")
    target_path = os.path.join(output_dir, repo_name)

    print(f"Restoring {repo_name}...")
    subprocess.run(["git", "clone", git_dir, target_path])
    print(f"✅ Restored at: {target_path}")


def find_all_git_repos(base_dir):
    repos = []
    for root, dirs, files in os.walk(base_dir):
        for d in dirs:
            if d.endswith(".git"):
                repos.append(os.path.join(root, d))
    return repos


def main(input_path, output_dir="restored_repos"):
    os.makedirs(output_dir, exist_ok=True)

    if input_path.endswith(".git"):
        restore_repo(input_path, output_dir)
    else:
        repos = find_all_git_repos(input_path)
        for repo in repos:
            restore_repo(repo, output_dir)