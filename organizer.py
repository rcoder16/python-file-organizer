"""
organizer.py
------------
Core logic for the Python File Organizer.
Handles extension mapping, folder creation, file scanning, and moving.
"""

from pathlib import Path
import shutil


# ---------------------------------------------------------------------------
# Extension → Category mapping
# ---------------------------------------------------------------------------

EXTENSION_MAP: dict[str, str] = {
    # Images
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".bmp": "Images", ".svg": "Images",
    ".webp": "Images", ".ico": "Images", ".tiff": "Images",

    # Documents
    ".doc": "Documents", ".docx": "Documents", ".txt": "Documents",
    ".odt": "Documents", ".rtf": "Documents", ".md": "Documents",
    ".csv": "Documents", ".xls": "Documents", ".xlsx": "Documents",
    ".ppt": "Documents", ".pptx": "Documents",

    # PDFs
    ".pdf": "PDFs",

    # Videos
    ".mp4": "Videos", ".mov": "Videos", ".avi": "Videos",
    ".mkv": "Videos", ".wmv": "Videos", ".flv": "Videos",
    ".webm": "Videos",

    # Audio
    ".mp3": "Audio", ".wav": "Audio", ".aac": "Audio",
    ".flac": "Audio", ".ogg": "Audio", ".m4a": "Audio",

    # Archives
    ".zip": "Archives", ".tar": "Archives", ".gz": "Archives",
    ".rar": "Archives", ".7z": "Archives", ".bz2": "Archives",
}

# All expected category folder names
CATEGORIES: list[str] = [
    "Images", "Documents", "PDFs",
    "Videos", "Audio", "Archives", "Others",
]


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def get_category(file: Path) -> str:
    """
    Return the category name for a given file based on its extension.

    Falls back to 'Others' for unrecognised extensions.

    Args:
        file: A Path object pointing to the file.

    Returns:
        A string category name, e.g. 'Images' or 'Others'.
    """
    return EXTENSION_MAP.get(file.suffix.lower(), "Others")


def create_category_folders(destination: Path) -> None:
    """
    Create all category sub-folders inside *destination* if they don't exist.

    Args:
        destination: The root folder where categories will be created.
    """
    for category in CATEGORIES:
        folder = destination / category
        folder.mkdir(parents=True, exist_ok=True)


def scan_files(source: Path) -> list[Path]:
    """
    Return a flat list of all *files* (not directories) directly inside source.

    Args:
        source: The folder to scan.

    Returns:
        A list of Path objects, one per file found.
    """
    return [item for item in source.iterdir() if item.is_file()]


def move_file(file: Path, destination: Path) -> bool:
    """
    Move *file* to the appropriate category sub-folder inside *destination*.

    If a file with the same name already exists at the target, the operation
    is skipped to avoid accidental data loss.

    Args:
        file:        The source file Path.
        destination: The root organizer folder.

    Returns:
        True if the file was moved successfully, False otherwise.
    """
    category = get_category(file)
    target_folder = destination / category
    target_path = target_folder / file.name

    if target_path.exists():
        print(f"  [SKIP] '{file.name}' already exists in '{category}' — skipping.")
        return False

    try:
        shutil.move(str(file), str(target_path))
        return True
    except PermissionError:
        print(f"  [ERROR] Permission denied: cannot move '{file.name}'.")
        return False
    except Exception as exc:  # noqa: BLE001
        print(f"  [ERROR] Unexpected error moving '{file.name}': {exc}")
        return False


# ---------------------------------------------------------------------------
# Orchestrator
# ---------------------------------------------------------------------------

def organize_folder(source: Path) -> dict[str, int]:
    """
    Orchestrate the full organisation process for *source*.

    Steps
    -----
    1. Validate that *source* exists and is a directory.
    2. Create category sub-folders inside *source*.
    3. Scan all files in *source* (top-level only).
    4. Move each file to its category folder.
    5. Return a summary dictionary.

    Args:
        source: Path to the folder the user wants to organise.

    Returns:
        A dict with keys 'scanned', 'moved', and 'skipped'.

    Raises:
        FileNotFoundError: If *source* does not exist.
        NotADirectoryError: If *source* is not a directory.
    """
    # --- Validate input path ------------------------------------------------
    if not source.exists():
        raise FileNotFoundError(f"The folder '{source}' does not exist.")
    if not source.is_dir():
        raise NotADirectoryError(f"'{source}' is not a directory.")

    # --- Prepare destination folders ----------------------------------------
    create_category_folders(source)

    # --- Scan -----------------------------------------------------------------
    files = scan_files(source)
    total_scanned = len(files)
    total_moved = 0

    print(f"\nFound {total_scanned} file(s) to process...\n")

    # --- Move -----------------------------------------------------------------
    for file in files:
        print(f"  → Moving '{file.name}' to '{get_category(file)}/'")
        if move_file(file, source):
            total_moved += 1

    total_skipped = total_scanned - total_moved

    return {
        "scanned": total_scanned,
        "moved":   total_moved,
        "skipped": total_skipped,
    }
