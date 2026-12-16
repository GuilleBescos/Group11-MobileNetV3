from pathlib import Path

import torch
import timm
import torchvision.transforms as T

MODEL_NAME = "mobilenetv3_small_100.lamb_in1k"

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "best_model.pth"
)

CLASSES = [
    "Angular Leaf Spot",
    "Bean Rust",
    "Healthy",
]

DEVICE = torch.device("cpu")

# Define la arquitectura
def create_model():
    return timm.create_model(
        MODEL_NAME,
        pretrained=False,
        num_classes=3,
    )

# Carga los pesos guardados
def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model checkpoint not found: {MODEL_PATH}"
        )

    model = create_model()

    state_dict = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True,
    )

    model.load_state_dict(state_dict)
    model.to(DEVICE)
    model.eval()

    return model

# Reproduce el preprocesamiento
def create_transform(model):
    config = timm.data.resolve_data_config(
        {},
        model=model,
    )

    return T.Compose([
        T.Resize(
            (224, 224),
            interpolation=T.InterpolationMode.BICUBIC,
            antialias=True,
        ),
        T.ToTensor(),
        T.Normalize(
            mean=config["mean"],
            std=config["std"],
        ),
    ])

# Realiza una predicción y devuelve las responsabilidades
def predict(image, model):
    transform = create_transform(model)

    image = image.convert("RGB")
    tensor = transform(image).unsqueeze(0)

    with torch.inference_mode():
        logits = model(tensor.to(DEVICE))
        probabilities = torch.softmax(logits, dim=1)[0]

    scores = probabilities.cpu().tolist()

    predicted_index = int(probabilities.argmax().item())

    return {
        "class": CLASSES[predicted_index],
        "confidence": scores[predicted_index],
        "scores": dict(zip(CLASSES, scores)),
    }