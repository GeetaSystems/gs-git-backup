def main():
    import argparse
    from gs_git_backup.gsbackup import main as backup_main
    from gs_git_backup.gsrestore import main as restore_main
    from gs_git_backup.config import get_credentials

    parser = argparse.ArgumentParser(prog="gs-git-backup")
    subparsers = parser.add_subparsers(dest="command")

    # Backup
    backup_parser = subparsers.add_parser("gsbackup", help="Backup repos")
    backup_parser.add_argument("repos", nargs="*")
    backup_parser.add_argument("--login", action="store_true", help="Force re-login")

    # Restore
    restore_parser = subparsers.add_parser("gsrestore", help="Restore repos")
    restore_parser.add_argument("input")
    restore_parser.add_argument("--output", default="restored_repos")

    # Login command
    subparsers.add_parser("login", help="Save GitHub credentials")

    args = parser.parse_args()

    if args.command == "gsbackup":
        backup_main(args.repos, force_login=args.login)
    elif args.command == "gsrestore":
        restore_main(args.input, args.output)
    elif args.command == "login":
        get_credentials(force_new=True)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()