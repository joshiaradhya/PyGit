<img width="1983" height="793" alt="image" src="https://github.com/user-attachments/assets/b3bd9f19-9fd9-489d-8610-d069fa6c9981" />
# pygit

A lightweight Git implementation built from scratch in Python for learning how version control systems work internally.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## About

**pygit** is a learning-focused project that recreates core Git functionality using pure Python. The goal is to understand how Git stores data, tracks changes, and manages commits by building the system step by step.

This project is inspired by the idea of implementing a simplified Git clone from scratch, without relying on Git’s internal codebase.

---

## Features

- Repository initialization (`init`)
- Object storage (`blob`, `tree`, `commit`)
- File hashing and object creation
- Staging area (`add`)
- Commit creation (`commit`)
- Commit history viewing (`log`)
- Branch support (planned)
- Checkout support (planned)

---

## Project Structure

```text
pygit/
├── pygit/                # Main package
│   ├── __init__.py
│   ├── repository.py
│   ├── objects.py
│   ├── index.py
│   └── commands/
├── tests/                # Unit tests
├── examples/             # Example usage
├── README.md
└── pyproject.toml
```

---

## Installation

Clone the repository and run the CLI locally:

```bash
git clone https://github.com/your-username/pygit.git
cd pygit
python -m pygit
```

Or install in editable mode during development:

```bash
pip install -e .
```

---

## Usage

Initialize a new repository:

```bash
python -m pygit init
```

Add a file to the staging area:

```bash
python -m pygit add README.md
```

Create a commit:

```bash
python -m pygit commit -m "Initial commit"
```

View commit history:

```bash
python -m pygit log
```

---

## Learning Goals

This project is designed to explore:

- How Git stores objects in `.git/objects`
- The difference between blobs, trees, and commits
- How the staging area works
- How commit history is represented as a directed graph
- How references and branches point to commits

---

## Roadmap

- [x] Repository initialization
- [x] Blob object creation
- [ ] Tree object support
- [ ] Commit object support
- [ ] Staging/index implementation
- [ ] Branching
- [ ] Checkout
- [ ] Merge support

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

This project is for educational purposes and is not intended to be a production-ready replacement for Git.