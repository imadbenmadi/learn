# Under the Hood · Learning Library

A book series on how software, systems, data and AI work, from the hardware up.

Open **index.html** (or the GitHub Pages site) to read the books online, download PDFs and track reading progress
section by section: tick sections as done, pin where to continue, and see progress per chapter and per book.

## How progress sync works

- Progress is one JSON file, `progress.json`, on the `progress` branch, read and written through the GitHub API.
  Anyone can view it; writing needs a GitHub token with **Contents: read and write** on this repository.
- Setup (once): in the library, *Unlock → First time? Set up sync*, paste a fine-grained token and choose a password.
  The token is encrypted in the browser (PBKDF2-SHA-256, 600,000 iterations, AES-256-GCM) and saved as `vault.json`
  on the `progress` branch. Every other browser only needs the password.
- Each change carries a timestamp, so two laptops editing at once merge instead of overwriting each other.

- `index.html`, `books.js` – the library page and its catalogue
- `books/NN-name/index.html` – each book as a single self-contained page
- `books/NN-name/book.pdf` – the same book as a PDF
- `assets/` – reader controls (`reader.js`, `reader.css`), progress sync (`sync.js`), section list (`sections.js`, generated)
- `tools/prepare_books.py` – run after adding or rebuilding a book: adds section ids, injects the reader, regenerates `sections.js`
- `jvsp/` – Java / Spring practice projects
