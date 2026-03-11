import os

structure = {
    "IR_Object_Detection": {
        "data": {
            "raw": {},
            "interim": {},
            "processed": {},
            "features": {}
        },
        "models": {},
        "src": {
            "components": {
                "data_validation.py": None,
                "preprocessing.py": None,
                "segmentation.py": None,
                "feature_extraction.py": None,
                "model_trainer.py": None,
                "inference.py": None
            },
            "pipeline": {
                "training_pipeline.py": None,
                "inference_pipeline.py": None
            },
            "utils": {
                "logger.py": None,
                "common.py": None
            },
            "entity": {
                "config_entity.py": None
            },
            "config": {
                "configuration.py": None
            }
        },
        "api": {
            "app.py": None
        },
        "configs": {
            "config.yaml": None
        },
        "experiments": {},
        "dvc.yaml": None,
        "params.yaml": None,
        "requirements.txt": None,
        "Dockerfile": None,
        "README.md": None,
        "main.py": None
    }
}


def create_structure(base_path, structure_dict):
    for name, content in structure_dict.items():
        path = os.path.join(base_path, name)

        if content is None:
            # create file
            with open(path, "w") as f:
                pass
        else:
            # create directory
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)


create_structure(".", structure)

print("Project structure created successfully!")