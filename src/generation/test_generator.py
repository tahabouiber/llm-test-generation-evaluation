import time

from models.qwen_client import generate_text
from experiments.logger import ExperimentLogger
from experiments.compiler_runner import CompilerRunner
from experiments.failure_classifier import FailureClassifier
from experiments.test_writer import TestWriter


class TestGenerator:

    def __init__(self, model_name="qwen3:8b"):
        self.model_name = model_name

        self.logger = ExperimentLogger()
        self.compiler = CompilerRunner()
        self.classifier = FailureClassifier()
        self.writer = TestWriter()

    # -----------------------------
    # PUBLIC API (main experiment)
    # -----------------------------
    def generate_and_evaluate(
        self,
        method_code: str,
        target_name: str,
        project_path: str,
        package_path: str
    ):
        """
        Full pipeline:
        LLM → write test → compile → classify → log
        """

        # ================
        # 1. Build prompt
        # ================
        prompt = self._build_prompt(method_code)

        # ================
        # 2. Start logging experiment
        # ================
        log = self.logger.start_experiment(
            model=self.model_name,
            target=target_name,
            input_code=method_code,
            prompt=prompt
        )

        # =========================
        # 3. LLM generation timing
        # =========================
        start_time = time.time()
        output = generate_text(prompt)
        end_time = time.time()

        generation_time = end_time - start_time

        log["generation_time_seconds"] = generation_time

        # =========================
        # 4. Save raw output file
        # =========================
        test_file_path = self.writer.write(
            project_path=project_path,
            package_path=package_path,
            test_code=output,
            class_name=target_name
        )

        # =========================
        # 5. Compile with Maven
        # =========================
        compile_result = self.compiler.run_single_test(
            project_path=project_path,
            test_class="OwnerControllerGeneratedTest"
        )

        # =========================
        # 6. Failure classification
        # =========================
        failure_type = self.classifier.classify(
            compile_result["stderr"]
        )

        # =========================
        # 7. Final experiment log
        # =========================
        log.update({
            "model": self.model_name,
            "target": target_name,
            "test_file": test_file_path,
            "output": output,
            "compile_success": compile_result["success"],
            "failure_type": failure_type,
            "stdout": compile_result["stdout"],
            "stderr": compile_result["stderr"]
        })

        # =========================
        # 8. Persist experiment
        # =========================
        log_file = self.logger.end_experiment(log, output)

        print("\n===================================")
        print(f"EXPERIMENT SAVED: {log_file}")
        print(f"GEN TIME: {generation_time:.2f}s")
        print(f"COMPILE: {compile_result['success']}")
        print(f"FAILURE TYPE: {failure_type}")
        print("===================================\n")

        return log

    # -----------------------------
    # PROMPT ENGINEERING
    # -----------------------------
    def _build_prompt(self, method_code: str) -> str:
        return f"""
You are an expert Java Spring Boot test engineer.

Generate ONLY a JUnit 5 test class.

STRICT RULES:
- Output ONLY Java code
- No explanations
- No markdown formatting
- Must compile in a Spring Boot project
- Include all required imports
- Use Mockito if needed
- Keep tests minimal and deterministic

METHOD TO TEST:
{method_code}
"""