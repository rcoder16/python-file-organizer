# 🗂️ Python File Organizer — MVP

A clean, beginner-friendly command-line tool that automatically sorts files in any folder into organised category sub-folders, based on file extension.

Built with **pure Python 3 standard library** — no third-party packages required.

---

## 📌 Features

- 📂 Scans any folder you point it to
- 🏷️ Categorises files by extension automatically
- 📁 Creates sub-folders only when needed:
  - `Images` — jpg, jpeg, png, gif, bmp, svg, webp, ico, tiff
  - `Documents` — doc, docx, txt, odt, rtf, md, csv, xls, xlsx, ppt, pptx
  - `PDFs` — pdf
  - `Videos` — mp4, mov, avi, mkv, wmv, flv, webm
  - `Audio` — mp3, wav, aac, flac, ogg, m4a
  - `Archives` — zip, tar, gz, rar, 7z, bz2
  - `Others` — anything not matched above
- ⏭️ Skips existing files safely (no overwrites)
- 🚫 Skips directories (only processes files)
- 📊 Displays a clean summary after organising

---

## 🛠️ Technologies Used

| Tool / Library | Purpose |
|---|---|
| Python 3.10+ | Core language |
| `pathlib` | Modern, cross-platform file path handling |
| `shutil` | Moving files between directories |

No third-party packages. No virtual environment required.

---

## 🚀 How to Run

### 1. Clone or download the project

```bash
git clone https://github.com/your-username/python-file-organizer.git
cd python-file-organizer
```

### 2. Run the script

```bash
python main.py
```

### 3. Enter the folder path when prompted

```
Enter the full path to the folder you want to organise:
> /home/user/Downloads
```

### 4. Done!

The tool will scan the folder, move the files, and show you a summary:

```
────────────────────────────────────
  ✅  Organisation complete!
────────────────────────────────────
  📂  Files scanned :  18
  📦  Files moved   :  17
  ⏭️   Files skipped :  1
────────────────────────────────────
```

---

## 📁 Example — Before & After

**Before:**

```
Downloads/
├── resume.pdf
├── holiday.jpg
├── notes.txt
├── presentation.pptx
├── archive.zip
├── song.mp3
└── movie.mp4
```

**After:**

```
Downloads/
├── PDFs/
│   └── resume.pdf
├── Images/
│   └── holiday.jpg
├── Documents/
│   ├── notes.txt
│   └── presentation.pptx
├── Archives/
│   └── archive.zip
├── Audio/
│   └── song.mp3
└── Videos/
    └── movie.mp4
```

---

## 📂 Project Structure

```
python-file-organizer/
├── main.py          # Entry point — CLI, banner, summary display
├── organizer.py     # Core logic — scanning, categorising, moving
├── requirements.txt # Empty (standard library only)
├── .gitignore       # Python gitignore
└── README.md        # This file
```

---

## 🔮 Future Improvements

- [ ] Add a `--dry-run` flag to preview changes without moving files
- [ ] Support recursive scanning of sub-folders
- [ ] Allow custom category-to-extension mapping via a config file (JSON/YAML)
- [ ] Add file-move logging to a `organizer.log` file
- [ ] Build an optional simple GUI with `tkinter`
- [ ] Add undo functionality by keeping a move history
- [ ] Package and publish to PyPI as a CLI tool

---

## 👤 Author

Built as a portfolio project demonstrating clean, modular Python development practices.

---

## 📄 License

MIT License — free to use, modify, and distribute.
