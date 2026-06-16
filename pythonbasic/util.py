import dataclasses
import yaml
import json
from pathlib import Path
WORK_DIR = Path(__file__).resolve().parent
CONFIG_FILE = WORK_DIR/"prompt_template.yaml"
@dataclasses.dataclass
class Input:
    prompt: str
    negative_prompt: str
    height: int
    width: int
    num_inference_steps: int
    refiner_inference_steps: int
    guidance_scale: float
    strength: float
    high_noise_frac: float
    seed: int
    scheduler: str
    num_images: int = 1
    image_url: dict = dataclasses.field(default_factory=dict)
def load_config():
    with open(CONFIG_FILE) as f:
        data = yaml.safe_load(f)
        return {**data.get("input")}
if __name__ == "__main__":
    config = load_config()
    print(config)
