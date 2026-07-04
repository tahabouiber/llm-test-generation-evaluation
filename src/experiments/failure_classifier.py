import re


class FailureClassifier:

    def classify(self, stderr: str):

        if not stderr:
            return "SUCCESS"

        if "cannot find symbol" in stderr:
            return self._classify_symbol_error(stderr)

        if "package" in stderr and "does not exist" in stderr:
            return "MISSING_IMPORT"

        if "method" in stderr and "cannot be applied" in stderr:
            return "METHOD_NOT_FOUND"

        if "constructor" in stderr:
            return "CONSTRUCTOR_MISMATCH"

        if "Spring" in stderr or "Context" in stderr:
            return "SPRING_CONTEXT_ERROR"

        if "COMPILATION ERROR" in stderr:
            return "COMPILATION_ERROR"

        return "UNKNOWN"

    def _classify_symbol_error(self, stderr: str):
        if "Repository" in stderr:
            return "MISSING_IMPORT"
        if "Controller" in stderr:
            return "MISSING_IMPORT"
        if "BindingResult" in stderr:
            return "MISSING_IMPORT"
        return "COMPILATION_ERROR"