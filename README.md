<img width="1983" height="793" alt="image" src="https://github.com/user-attachments/assets/b3bd9f19-9fd9-489d-8610-d069fa6c9981" />

# PyGit

A complete Git implementation built from scratch in Python, designed to demonstrate the internal workings of a distributed version control system.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Version](https://img.shields.io/badge/Version-1.0-success.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## About

**PyGit** is a fully functional educational Git implementation written in pure Python. It recreates the core mechanics of Git, including repository initialization, object storage, staging, commits, branches, checkout, merge operations, and commit history traversal.

The project was built to provide a practical understanding of how Git manages version control internally, from storing objects in the repository database to tracking references and constructing commit graphs.

---

## Features

- Repository initialization (`init`)
- Blob object creation and storage
- Tree object construction
- Commit object creation
- Staging area management (`add`)
- Commit history viewing (`log`)
- Branch creation and management
- Checkout support
- Merge support
- SHA-1 object hashing
- Reference and HEAD management
- Git-compatible repository structure

---

## Project Structure

```text
pygit/
├── pygit/                # Main package
│   ├── __init__.py
│   ├── repository.py
│   ├── objects.py
│   ├── index.py
│   ├── refs.py
│   └── commands/
├── tests/                # Unit tests
├── examples/             # Example usage
├── README.md
└── pyproject.toml
```

---

## Installation

Clone the repository and install the package locally:

```bash
git clone https://github.com/your-username/pygit.git
cd pygit
pip install -e .
```

---

## Usage

Initialize a new repository:

```bash
pygit init
```

Add files to the staging area:

```bash
pygit add README.md
```

Create a commit:

```bash
pygit commit -m "Initial commit"
```

View commit history:

```bash
pygit log
```

Create and switch branches:

```bash
pygit branch feature-x
pygit checkout feature-x
```

Merge branches:

```bash
pygit checkout main
pygit merge feature-x
```

---

## How It Works

`pygit` replicates Git’s internal storage model by:

- Storing file contents as <Bold>blob objects</Bold>.
- Representing directory structures as <Bold>tree objects</Bold>.
- Recording repository states as <Bold>commit objects</Bold>.
- Maintaining references for branches and `HEAD`.
- Using SHA-1 hashes to identify and retrieve stored objects.

This design mirrors the core principles of Git while remaining accessible for educational exploration.

---

## Example Workflow

```bash
pygit init
echo "Hello, pygit!" > hello.txt
pygit add hello.txt
pygit commit -m "Add hello.txt"
pygit log
```

---

## Testing

Run the test suite with:

```bash
pytest
```

---

## Learning Outcomes

Building `pygit` demonstrates an understanding of:

- Distributed version control concepts
- Content-addressable storage
- Object hashing and serialization
- Staging area and commit workflows
- Branching and reference management
- Commit graph traversal
- Merge mechanics and conflict resolution

---

## Contributing

Contributions, suggestions, and discussions are welcome. Feel free to open an issue or submit a pull request.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Acknowledgements

- Git’s official documentation
- *Building Git* by James Coglan
- *Write Yourself a Git* tutorial

`pygit` is an educational project and is intended to help developers understand Git by building its core features from first principles.