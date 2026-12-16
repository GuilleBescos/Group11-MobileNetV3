from pathlib import Path
import random

import numpy as np
import torch
import timm
import torchvision.transforms as T

from datasets import load_dataset
from torch.utils.data import DataLoader


MODEL_NAME = "mobilenetv3_small_100.lamb_in1k"

OUTPUT_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "best_model.pth"
)

LEARNING_RATE = 1e-4
EPOCHS = 30
BATCH_SIZE = 32
SEED = 42

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def main():
    set_seed(SEED)

    dataset = load_dataset(
        "AI-Lab-Makerere/beans"
    )

    model = timm.create_model(
        MODEL_NAME,
        pretrained=True,
        num_classes=3,
    ).to(DEVICE)

    config = timm.data.resolve_data_config(
        {},
        model=model,
    )

    normalization = T.Normalize(
        mean=config["mean"],
        std=config["std"],
    )

    resize = T.Resize(
        (224, 224),
        interpolation=T.InterpolationMode.BICUBIC,
        antialias=True,
    )

    train_transform = T.Compose([
        resize,
        T.RandomHorizontalFlip(),
        T.RandomVerticalFlip(),
        T.RandomRotation(15),
        T.ToTensor(),
        normalization,
    ])

    def collate(batch):
        images = torch.stack([
            train_transform(item["image"].convert("RGB"))
            for item in batch
        ])

        labels = torch.tensor(
            [item["labels"] for item in batch],
            dtype=torch.long,
        )

        return images, labels

    # Entrenamiento final con train + validation.
    training_data = dataset["train"].select(
        range(len(dataset["train"]))
    )

    from datasets import concatenate_datasets

    training_data = concatenate_datasets([
        training_data,
        dataset["validation"],
    ])

    loader = DataLoader(
        training_data,
        batch_size=BATCH_SIZE,
        shuffle=True,
        collate_fn=collate,
        num_workers=0,
    )

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=LEARNING_RATE,
    )

    loss_fn = torch.nn.CrossEntropyLoss()

    for epoch in range(EPOCHS):
        model.train()

        total_loss = 0.0

        for images, labels in loader:
            images = images.to(DEVICE)
            labels = labels.to(DEVICE)

            optimizer.zero_grad(set_to_none=True)

            logits = model(images)
            loss = loss_fn(logits, labels)

            loss.backward()
            optimizer.step()

            total_loss += loss.item() * images.size(0)

        average_loss = total_loss / len(training_data)

        print(
            f"Epoch {epoch + 1}/{EPOCHS} "
            f"- Loss: {average_loss:.4f}"
        )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    torch.save(
        model.cpu().state_dict(),
        OUTPUT_PATH,
    )

    print(f"Model saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()