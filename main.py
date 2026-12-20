import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "guard-dog.png")
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    size = os.path.getsize(source)
    if size > 1024 * 1024:
        raise ValueError(f"entry image must be at most 1 MiB, got {size} bytes")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
