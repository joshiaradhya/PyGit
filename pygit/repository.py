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

    def repo_file(self, *path, mkdir=False):
        parent = self.repo_dir (
            *path[:-1],
            mkdir=mkdir
        )
        if parent is None:
            return None
        return self.repo_path(*path)

    def repo_find(path=".", required=True):
        path = Path(path).resolve()
        while True:
            if (path / ".git").is_dir():
                return GitRepository(path)
            parent = path.parent
            if parent == path:
                if required:
                    raise RepositoryError(
                        "No Git repository found."
                    )
                return None
            path = parent

    def repo_create(path):
        repo = GitRepository(path, force=True)

        if repo.worktree.exists():
            if not repo.worktree.is_dir():
                raise RepositoryError(
                    f"{repo.worktree} is not a directory."
                )
        else:
            repo.worktree.mkdir(parents=True)

        repo.repo_dir(mkdir=True)
        repo.repo_dir("branches", mkdir=True)
        repo.repo_dir("objects", mkdir=True)
        repo.repo_dir("refs", "tags", mkdir=True)
        repo.repo_dir("refs", "heads", mkdir=True)

        with repo.repo_file("description").open(
                "w",
                encoding="utf-8"
        ) as f:
            f.write(
                "Unnamed repository; edit this file "
                "to name the repository.\n"
            )

        with repo.repo_file("HEAD").open(
                "w",
                encoding="utf-8"
        ) as f:
            f.write("ref: refs/heads/main\n")

        return repo

    def repo_default_config(self):
        config = configparser.ConfigParser()

        config.add_section("core")

        core = config["core"]

        core["repositoryformatversion"] = "0"
        core["filemode"] = "false"
        core["bare"] = "false"

        return config

