"""Train and save the shared AQUASENSE AI synthetic demonstration models."""
from .model_service import train_models, save_models

if __name__ == "__main__":
    trained = train_models()
    folder = save_models(trained)
    print(f"Saved trained models to: {folder}")
    print("Classifier metrics:", trained[3])
    print("Regression metrics:", trained[4])
