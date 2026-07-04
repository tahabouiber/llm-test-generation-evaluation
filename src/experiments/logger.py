import json
import time
import uuid
from datetime import datetime
from pathlib import Path


class ExperimentLogger:
    def __init__(self, output_dir="results/logs"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def start_experiment(self, model: str, target: str, input_code: str, prompt: str):
        return {
            "experiment_id": str(uuid.uuid4()),
            "model": model,
            "target": target,
            "input_code": input_code,
            "prompt": prompt,
            "start_time": time.time(),
            "timestamp": datetime.utcnow().isoformat()
        }

    def end_experiment(self, log: dict, output: str):
        log["end_time"] = time.time()
        log["generation_time_seconds"] = log["end_time"] - log["start_time"]
        log["output"] = output

        file_path = self.output_dir / f"{log['experiment_id']}.json"

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2)

        return str(file_path)