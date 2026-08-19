# Py Book Search

A command-line book search system written in Python. Search the [Project Gutenberg](https://www.gutenberg.org/) catalog through the [Gutendex](https://gutendex.com/) API, sign up or log in, and browse book details — all from your terminal.

## Features

- **Book search** — search the Project Gutenberg catalog by title via the Gutendex API, sorted by popularity.
- **Rich results** — each match shows the title, author(s), summary, languages, a plain-text download link, and the download count.
- **User accounts** — sign up and log in with a username/password (stored in `users.txt`).
- **Session tracking** — logged-in users get a session ID (stored in `sessions.txt`) that is validated before searches and cleaned up on logout.
- **Configurable results** — limit how many results to return per search (defaults to 5).

> [!NOTE]
> Authentication and sessions are implemented with plain-text files for learning purposes only. Do **not** use real credentials — this is not a secure auth system.

## How it works

The core flow lives in `main.py`:

1. The user signs up or signs in. On success, a session ID is generated and stored.
2. From the main menu, the user searches for a book by name (option 1).
3. `search_book()` queries `https://gutendex.com/books?search=<name>&sort=popular` with the `requests` library.
4. `show_results()` prints the title, authors, summary, languages, download link, and download count for each result.
5. Exiting the program logs the user out and removes their session ID.

Helper modules:
- `tester.py` / `requesttest.py` — throwaway scripts used during development to probe the Gutendex API and save JSON responses (e.g. `bookjson.json`, `bookjsontest*.json`).

## Getting started

### Prerequisites

- Python 3.12 or newer

### Installation

```bash
# Clone or enter the project directory
cd py-end-project

# Create a virtual environment (recommended)
python -m venv py-end-prj
py-end-prj\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Usage

```bash
python main.py
```

Then follow the prompts:

```
Welcome to the Book Search System!
Options:
1. Search for a book
2. Sign in/ Sign up
3. Exit
```

1. Choose **2** to sign up (new user) or sign in (existing user). Usernames and passwords must be at least 8 characters.
2. Choose **1** to search for a book. Enter a book name and, optionally, the number of results.
3. Choose **3** to exit — your session is logged out automatically.

## Project structure

```
py-end-project/
├── main.py            # CLI entry point: search, auth, and session logic
├── tester.py          # Dev script: probes the Gutendex API (gitignored)
├── requesttest.py     # Dev script: fetches search results to JSON (gitignored)
├── users.txt          # Stored usernames and passwords (gitignored)
├── sessions.txt       # Active session IDs (gitignored)
├── bookjson*.json     # Sample API responses (gitignored)
├── requirements.txt   # Python dependencies
├── pyproject.toml     # Project metadata (uv/pip project config)
└── py-end-prj/        # Virtual environment
```

## API reference

This project depends on the [Gutendex](https://gutendex.com/) HTTP API. The relevant endpoint is:

```
GET https://gutendex.com/books?search={book_name}&sort=popular
```

Search terms must be URL-encoded (spaces become `%20`).

## License

Released under the [MIT License](LICENSE).
