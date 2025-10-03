
# Рекурсивне копіювання файлів із сортуванням за розширенням.
# Запуск: python3 task_1.py SRC [DST]

from pathlib import Path
import shutil
import sys

def copy_sorted(src: Path, dst: Path) -> None:
    try:
        for item in src.iterdir():
            if item.is_dir():
                copy_sorted(item, dst)
            elif item.is_file():
                ext = item.suffix.lower().lstrip('.') or 'no_ext'
                bucket = dst / ext
                bucket.mkdir(parents=True, exist_ok=True)
                target = bucket / item.name
                if target.exists():
                    print(f"skip (exists): {target}")
                    continue
                try:
                    shutil.copy2(item, target) 
                    print(f"copied: {item} -> {target}")
                except Exception as e:
                    print(f"copy error: {item} -> {e}")
    except Exception as e:
        print(f"read error: {src} -> {e}")

def main():
    if not (2 <= len(sys.argv) <= 3):
        print("Usage: python3 task_1.py SRC [DST]")
        sys.exit(1)

    src = Path(sys.argv[1]).expanduser()
    dst = Path(sys.argv[2]).expanduser() if len(sys.argv) == 3 else Path("dist")

    if not src.exists() or not src.is_dir():
        print("SRC має існувати і бути текою")
        sys.exit(1)

    dst.mkdir(parents=True, exist_ok=True)
    copy_sorted(src, dst)

if __name__ == "__main__":
    main()
