from extraction.class_extractor import extract_class
from generation.test_generator import TestGenerator

file_path = "datasets/spring-petclinic/.../OwnerController.java"

data = extract_class(file_path)

generator = TestGenerator(model_name="qwen3:8b")

result = generator.generate_and_evaluate(
    method_code=data["source_code"],
    target_name="OwnerController",
    project_path="datasets/spring-petclinic",
    package_path="src/test/java/org/springframework/samples/petclinic/owner"
)

print(result)