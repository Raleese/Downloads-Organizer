from pathlib import Path
import json
import shutil

downloads = Path.home() / "Downloads"
config_file = Path(__file__).parent / "config.json"

def load_extension_map(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)

    ext_map : dict[str, str] = {}
    for category, extensions in raw.items():
        for ext in extensions:
            normalized = ext.lower().strip()
            if not normalized.startswith("."):
                normalized = "." + normalized
            ext_map[normalized] = category
    return ext_map

def get_type(file_path: Path, ext_map: dict[str, str]) -> str:
    if len(file_path.suffix) >= 2:
        multi = "".join(file_path.suffixes[-2:]).lower()
        if multi in ext_map:
            return ext_map[multi]

    ext = file_path.suffix.lower()
    return ext_map.get(ext, "Other")

def organize():
    ext_map = load_extension_map(config_file)

    for file in downloads.iterdir():
        if file.is_file():
            category = get_type(file, ext_map)

            destination_folder = downloads / category
            destination_folder.mkdir(exist_ok=True)

            destination = destination_folder / file.name

            if destination.exists():
                print("Skipped: ", file.name)
                continue

            shutil.move(str(file), str(destination))
            print(file.name, " -> ", category)

if __name__ == "__main__":
    organize()