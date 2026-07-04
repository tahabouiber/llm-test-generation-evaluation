from pathlib import Path


class TestWriter:

    def write(self, project_path: str, package_path: str, test_code: str, class_name: str):

        file_path = Path(project_path) / package_path / f"{class_name}Test.java"

        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(test_code)

        return str(file_path)