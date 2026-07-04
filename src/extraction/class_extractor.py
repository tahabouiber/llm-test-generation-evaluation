from pathlib import Path

def extract_class(path):
    return {
        "class_name": Path(path).stem,
        "source_code": Path(path).read_text(encoding="utf-8")
    }