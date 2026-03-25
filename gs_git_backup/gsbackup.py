import os
import requests
import subprocess
import zipfile
from gs_git_backup.config import get_credentials

BACKUP_DIR = "github_backup"
os.makedirs(BACKUP_DIR, exist_ok=True)


def get_all_repos(username, headers):
    repos = []
    page = 1
    while True:
        url = f"https://api.github.com/user/repos?per_page=100&page={page}"
        res = requests.get(url, headers=headers).json()
        if not res:
            break
        repos.extend(res)
        page += 1
    return repos


def get_selected_repos(username, headers, repo_names):
    all_repos = get_all_repos(username, headers)
    return [repo for repo in all_repos if repo["name"] in repo_names]


def save_json(url, path, headers):
    res = requests.get(url, headers=headers)
    with open(path, "w", encoding="utf-8") as f:
        f.write(res.text)


def clone_repo(repo_url, path):
    subprocess.run(["git", "clone", "--mirror", repo_url, path])


def zip_folder(folder_path, zip_path):
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                full_path = os.path.join(root, file)
                z.write(full_path, os.path.relpath(full_path, folder_path))


def backup_repo(repo, headers):
    name = repo["name"]
    print(f"Backing up: {name}")

    repo_dir = os.path.join(BACKUP_DIR, name)
    os.makedirs(repo_dir, exist_ok=True)

    clone_repo(repo["clone_url"], os.path.join(repo_dir, "repo.git"))

    save_json(repo["url"] + "/issues?state=all", f"{repo_dir}/issues.json", headers)
    save_json(repo["url"] + "/pulls?state=all", f"{repo_dir}/pulls.json", headers)
    save_json(repo["url"] + "/releases", f"{repo_dir}/releases.json", headers)
    save_json(repo["url"] + "/contributors", f"{repo_dir}/contributors.json", headers)

    zip_path = os.path.join(BACKUP_DIR, f"{name}.zip")
    zip_folder(repo_dir, zip_path)
    print(f"✅ Done: {name}.zip")


def main(selected_repos=None, force_login=False):
    username, token = get_credentials(force_login)
    headers = {"Authorization": f"token {token}"}

    if selected_repos:
        repos = get_selected_repos(username, headers, selected_repos)
    else:
        repos = get_all_repos(username, headers)

    for repo in repos:
        backup_repo(repo, headers)