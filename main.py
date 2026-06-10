"""
main.py
-------
Entry point for the Python File Organizer.

Run this script directly:
    python main.py

The user will be prompted for a folder path, and the organizer will
sort all files into category sub-folders automatically.
"""

from pathlib import Path

from organizer import organize_folder


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

BANNER = r"""
 ____        _   _                  ___                        _
|  _ \ _   _| |_| |__   ___  _ __  / _ \ _ __ __ _  __ _ _ __ (_)_______ _ __
| |_) | | | | __| '_ \ / _ \| '_ \| | | | '__/ _` |/ _` | '_ \| |_  / _ \ '__|
|  __/| |_| | |_| | | | (_) | | | | |_| | | | (_| | (_| | | | | |/ /  __/ |
|_|    \__, |\__|_| |_|\___/|_| |_|\___/|_|  \__, |\__,_|_| |_|_/___\___|_|
       |___/                                  |___/
                        Python File Organizer — MVP v1.0
"""


def print_banner() -> None:
    """Print the application banner."""
    print(BANNER)


def print_summary(summary: dict[str, int]) -> None:
    """
    Print a formatted summary table after organising is complete.

    Args:
        summary: Dict returned by organize_folder() with keys
                 'scanned', 'moved', and 'skipped'.
    """
    divider = "─" * 36
    print(f"\n{divider}")
    print("  ✅  Organisation complete!")
    print(divider)
    print(f"  📂  Files scanned :  {summary['scanned']}")
    print(f"  📦  Files moved   :  {summary['moved']}")
    print(f"  ⏭️   Files skipped :  {summary['skipped']}")
    print(f"{divider}\n")


def get_folder_path() -> Path:
    """
    Prompt the user for a folder path and return it as a Path object.

    Keeps prompting until a non-empty value is entered.

    Returns:
        A Path object representing the user-supplied folder.
    """
    while True:
        raw = input("Enter the full path to the folder you want to organise:\n> ").strip()
        if raw:
            return Path(raw)
        print("  ⚠️  Path cannot be empty. Please try again.\n")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    """
    Main entry point.

    Workflow:
        1. Display the banner.
        2. Collect the target folder path from the user.
        3. Run the organiser.
        4. Display the summary.
    """
    print_banner()

    folder_path = get_folder_path()

    print(f"\n🔍  Scanning: {folder_path.resolve()}")

    try:
        summary = organize_folder(folder_path)
        print_summary(summary)

    except FileNotFoundError as err:
        print(f"\n  ❌  Error: {err}")
        print("  Please check the path and try again.\n")

    except NotADirectoryError as err:
        print(f"\n  ❌  Error: {err}")
        print("  The path must point to a folder, not a file.\n")

    except PermissionError:
        print("\n  ❌  Error: You do not have permission to access this folder.\n")

    except Exception as exc:  # noqa: BLE001
        print(f"\n  ❌  Unexpected error: {exc}\n")


if __name__ == "__main__":
    main()
