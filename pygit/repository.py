from pathlib import Path
import configparser

class RepositoryError(Exception):
    pass

class GitRepository:
    def __init__(self, path, force=False):
        self.worktree = Path(path).resolve()
        self.gitdir = self.worktree / ".git"
        self.conf = configparser.ConfigParser()

        if not (force or self.gitdir.is_dir()):
            raise RepositoryError(
                f"{self.gitdir} is not a Git repository."
            )

        self._load_config(force)

    def _load_config(self, force):

        cf = self.gitdir / "config"

        if not cf.exists():
            if force:
                return

            raise RepositoryError(
                "Configuration file is missing."
            )

        try:
            self.conf.read(cf)
        except configparser.Error as e:
            raise RepositoryError(
                f"Invalid Git configuration: {e}"
            )

        if force:
            return

        if "core" not in self.conf:
            raise RepositoryError(
                "Configuration missing [core] section."
            )

        core = self.conf["core"]

        if "repositoryformatversion" not in core:
            raise RepositoryError(
                "Missing repositoryformatversion."
            )

        try:
            version = int(core["repositoryformatversion"])
        except ValueError:
            raise RepositoryError(
                "repositoryformatversion must be an integer."
            )

        if version != 0:
            raise RepositoryError(
                f"Unsupported repository format version {version}."
            )

    def repo_path(self, *path):
        return self.gitdir.joinpath(*path)

    def repo_dir(self, *path, mkdir=False):
        dir_path = self.repo_path(*path)

        if dir_path.exists():
            if dir_path.is_dir():
                return dir_path

            raise RepositoryError(
                f"{dir_path} is not a directory."
            )

        if mkdir:
            dir_path.mkdir(
                parents=True,
                exist_ok=True
            )
            return dir_path

        return None
