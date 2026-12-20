# Group 11 - MobileNetV3

## ACME Agriculture Assistant System

**Deep Learning and Software Engineering | Milestone 3**
Universidad Politécnica de Madrid | 2026–2027
Developed by:
+ Ainhoa Carbajo Orgaz
+ Guillermo Bescos Aznar
+ Diego Garcia Junceda

---

## 1. Project Description

ACME Agriculture Assistant System (ACME-AAS) is a deep learning application designed to assist in the preliminary identification of diseases affecting bean leaves.

The system uses a fine-tuned MobileNetV3-Small convolutional neural network (CNN) to classify images into three categories:
1. Angular Leaf Spot
2. Bean Rust
3. Healthy

The application provides a web-based interface developed with Streamlit, allowing users to upload images and obtain classification results with confidence scores.

The application is packaged using Docker to simplify deployment across different operating systems without requiring users to install Python or machine learning dependencies manually.

> Disclaimer: Predictions are intended for preliminary assessment only and should not replace professional agricultural diagnosis.

---

## 2. Techonolgies

| Technology | Purpose |
| --- | --- |
| Python 3.12 | Main programming language |
| PyTorch 2.9.0 | Deep learning framework |
| torchvision 0.24.0 |Image preprocessing |
| timm | MobileNetV3 model architecture |
| Streamlit | Web-based user interface |
| Pillow | Image loading and validation |
| NumPy | Numerical operations |
| Hugging Face Datasets |	Training dataset access |
| Docker | Application containerization | 
| Docker Compose | Simplified container management | 

The Docker image uses CPU-based inference to avoid dependencies on CUDA, ROCm, or specific GPU hardware.

---

## 3. Project Structure

Group11-MobileNetV3/
<br>│
<br>├── app/
<br>│   ├── __init__.py
<br>│   ├── main.py
<br>│   ├── interface.py
<br>│   └── inference.py
<br>│
<br>├── models/
<br>│   └── best_model.pth
<br>│
<br>├── training/
<br>│   └── train.py
<br>│
<br>├── Dockerfile
<br>├── .dockerignore
<br>├── compose.yaml
<br>├── requirements.txt
<br>└── README.md

**Main components:**
+ main.py: Application entry point.
+ interface.py: Streamlit interface, image validation, and result visualization.
+ inference.py: Model loading, preprocessing, and classification.
+ best_model.pth: Fine-tuned MobileNetV3 weights.
+ train.py: Model training and checkpoint generation.
+ Dockerfile: Container configuration.
+ compose.yaml: Docker Compose configuration.
+ requirements.txt: Python dependencies.

---

## 4. Requirements

To run the application using Docker, the following software is required:
+ Docker Desktop (Windows or Linux) or Docker Engine (Linux).
+ Git (recommended for cloning the repository).
+ A compatible web browser.
+ Internet access for the initial Docker image build.
+ Python, PyTorch, and the other dependencies do not need to be installed locally when using Docker.
+ The application runs on CPU, so a dedicated GPU is not required.
+ The current image configuration targets Linux x86-64 (amd64). Other architectures require compatibility testing.

---

## 5. Instalation and execution

### 5.1 Clone the repository

Open a terminal and clone the repository:
```bash
git clone git@github.com:GuilleBescos/Group11-MobileNetV3.git
```

Navigate to the project directory:
```bash
cd Group11-MobileNetV3
```

### 5.2 Linux
**Step 1. Install Docker**
Install Docker Engine or Docker Desktop using the https://docs.docker.com/engine/install/ubuntu/.

**Step 2. Start Docker**
```
sudo systemctl start docker
```
Verify Docker is running:
```
docker info
```

**Step 3. Build the Docker image**
From project root:
```
docker build -t group11-mobilenetv3:1.0 .
```

**Step 4. Run the container**
```
docker run --rm -p 8501:8501 group11-mobilenetv3:1.0
```

**Step 5. Access the application**
Open your browser and navigate to:
```
http://localhost:8501
```

**Step 6. Stop the application**
Press Ctrl + C in the terminal running Docker.

## 5.3 Windows

**Step 1. Install Docker Desktop**
Download and install Docker Desktop for Windows.
Ensure that Docker Desktop is configured to use Linux containers with the WSL 2 backend.

**Step 2. Start Docker Desktop**
Open Docker Desktop and wait until the Docker Engine is running.

**Step 3. Open PowerShell**
Clone the repository:
```
git clone git@github.com:GuilleBescos/DL.G11.git
```

Navigate to the project:
```
cd DL.G11
```

**Step 4. Build the Docker image**
```
docker build -t group11-mobilenetv3:1.0 .
```

**Step 5. Run the application**
```
docker run --rm -p 8501:8501 group11-mobilenetv3:1.0
```

**Step 6. Open the interface**
Navigate to:
```
http://localhost:8501
```

Step 7. Stop the application
Press Ctrl + C in PowerShell.

---

## 6. How the application works

The application follows a simple image classification pipeline:

**Step 1. Image Upload**
The user uploads a JPEG or PNG image through the Streamlit interface.

**Step 2. Image Validation**
The application verifies that:
+ The file is a valid JPEG or PNG image.
+ The file size does not exceed 10 MB.
+ The image can be processed by Pillow, regardless of its original resolution.

**Step 3. Image Preprocessing**
The image is:
+ Converted to RGB.
+ Resized to 224 × 224 pixels using bicubic interpolation.
+ Converted into a PyTorch tensor.
+ Normalized using the model's ImageNet normalization parameters.

**Step 4. Model Inference**
The preprocessed image is passed to the fine-tuned MobileNetV3-Small network.
The model runs in evaluation mode using CPU inference.

**Step 5. Classification**
The model generates three output scores, which are converted into probabilities using Softmax.
The class with the highest probability is selected.

**Step 6. Result Visualization**
The interface displays:
+ Predicted class.
+ Confidence percentage.
+ Probability distribution across the three classes.
+ A warning when the maximum confidence is below 70%.
+ Predictions below this threshold are considered inconclusive.

---

## 7. Model training

The model was developed using transfer learning from a MobileNetV3-Small network pretrained on ImageNet-1K.

The training dataset is the Beans Dataset, published by Makerere AI Lab.
The selected training configuration is:

| Parameter | Value |
| --- | --- |
| Architecture |MobileNetV3-Small | 
| Pretraining | ImageNet-1K | 
| Learning rate | 0.0001 | 
| Fine-tuning | Full network | 
| Epochs | 30 |
| Batch size | 32 |
| Optimizer | AdamW |
| Loss function	| Cross-Entropy |

These hyperparameters were selected through a Design of Experiments study conducted in Milestone 2.

**Retraining the Model**
Training is optional when running the application because the trained weights are already stored in:
```
models/best_model.pth
```
To retrain the model, install Python 3.12 and the dependencies listed in requirements.txt.

For the CPU environment, install PyTorch using:
```
python -m pip install torch==2.9.0 torchvision==0.24.0 --index-url https://download.pytorch.org/whl/cpu
```
Install the remaining dependencies from requirements.txt.

Then execute:
```
python training/train.py
```

The script downloads the dataset and pretrained weights if necessary, trains the model, and saves the resulting checkpoint.

> Note: Training is performed outside the Docker inference container. Retraining is not required to use the web interface.

---

## 8. Running Without Docker

For development purposes, the application can also run directly using Python.

**Step 1. Create a virtual environment**
Linux:
```
python3.12 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:
```
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Step 2. Install dependencies**
Install the CPU versions of PyTorch and torchvision, followed by the remaining packages in requirements.txt.

Linux:
```
python -m pip install torch==2.9.0 torchvision==0.24.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
```

Windows PowerShell:
```
python -m pip install torch==2.9.0 torchvision==0.24.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
```

**Step 3. Start Streamlit**
Linux:
```
PYTHONPATH=. python -m streamlit run app/main.py
```

Windows PowerShell:
```
$env:PYTHONPATH = (Get-Location).Path
python -m streamlit run app/main.py
```

**Step 4. Open the application**
```
http://localhost:8501
```

---

## 9. Troubleshooting

| Problem | Possible Solution |
| --- | --- |
| Docker daemon not running	| Start Docker Desktop or Docker Engine |
| Port 8501 already in use | Stop the existing application or use port 8502 | 
| ModuleNotFoundError: app | Verify that PYTHONPATH=/app is configured in the Dockerfile |
| Model checkpoint not found | Verify models/best_model.pth exists |
| Docker image build fails | Check Docker connectivity and available disk space |
| Image rejected | Use a valid JPEG/PNG image smaller than 10 MB |
| Application not accessible | Verify Docker is running and port 8501 is published |

To use an alternative port:
```
docker run --rm -p 8502:8501 group11-mobilenetv3:1.0
```

Then open:
```
http://localhost:8502
```

---

## 10. Portability

The application is containerized to simplify deployment on different computers.
Docker provides a consistent Python environment with the required libraries and trained model.
The application does not require GPU acceleration, CUDA, or ROCm.
Compatibility must be verified on the target hardware and Docker installation.

---

## 11. References
[PyTorch](https://pytorch.org/)
[Streamlit](https://streamlit.io/)
[Docker](https://www.docker.com/)
[MobileNetV3-Small Model](https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k)
[Beans Dataset](https://huggingface.co/datasets/AI-Lab-Makerere/beans)
