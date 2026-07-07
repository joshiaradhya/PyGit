from pathlib import Path
import configparser

class GitRepository:
    def __init__(self, path, force=False):
        self.worktree = Path(path).resolve()
        self.gitdir = self.worktree / ".git"
        self.conf = configparser.ConfigParser()