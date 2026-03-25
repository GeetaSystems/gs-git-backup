import os
import json
import getpass

CONFIG_DIR = os.path.join(os.path.expanduser("~"), ".gs_git_backup")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")


def ensure_config_dir():
    os.makedirs(CONFIG_DIR, exist_ok=True)


def save_config(username, token):
    ensure_config_dir()
    data = {"username": username, "token": token}
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f)
    # Print path when saving
    print(f"✅ Credentials saved at: {CONFIG_FILE}")


def load_config():
    if not os.path.exists(CONFIG_FILE):
        return None
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


def prompt_credentials():
    username = input("Enter GitHub username: ")
    token = getpass.getpass("Enter GitHub token (hidden): ")
    save_config(username, token)
    return username, token


def get_credentials(force_new=False):
    """
    Returns (username, token)
    Prints path to credentials file
    """
    if not force_new:
        config = load_config()
        if config:
            print(f"✅ Using existing credentials at: {CONFIG_FILE}")
            return config["username"], config["token"]
    return prompt_credentials()