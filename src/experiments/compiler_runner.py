import subprocess


class CompilerRunner:

    def run_single_test(self, project_path: str, test_class: str):
        """
        Runs ONLY the generated test class.
        """

        process = subprocess.run(
            ["mvn", f"-Dtest={test_class}", "test"],
            cwd=project_path,
            capture_output=True,
            text=True
        )

        return {
            "success": process.returncode == 0,
            "stdout": process.stdout,
            "stderr": process.stderr
        }