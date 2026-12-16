# TODO - Group 11 MobileNetV3

## Milestone 3 - Pre-Submission Checklist

**Project:** ACME Agriculture Assistant System (ACME-AAS)  
**Course:** Deep Learning and Software Engineering  
**University:** Universidad Politécnica de Madrid  
**Deadline:** January 8, 2027 - 14:00

---

## 1. Current Progress

The following components have been implemented and successfully
executed on Ubuntu Linux.

- [x] Implement MobileNetV3-Small using PyTorch.
- [x] Implement the model training script.
- [x] Generate the trained model checkpoint (`best_model.pth`).
- [x] Implement model inference.
- [x] Implement the Streamlit web interface.
- [x] Implement image upload functionality.
- [x] Display classification results and confidence scores.
- [x] Create the Dockerfile.
- [x] Configure CPU-based PyTorch inference.
- [x] Build and execute the Docker container.
- [x] Access Streamlit through `localhost:8501`.
- [x] Successfully classify an uploaded image inside Docker.

---

## 2. Model Evaluation

**Priority: HIGH**

The selected model configuration was determined during Milestone 2
using a Design of Experiments approach.

Selected hyperparameters:

- Architecture: MobileNetV3-Small
- Learning rate: 0.0001
- Fine-tuning: Full network
- Epochs: 30
- Batch size: 32
- Optimizer: AdamW

### Pending Tasks

- [ ] Implement an independent model evaluation script.
- [ ] Evaluate the final model on the 128-image test dataset.
- [ ] Calculate test accuracy.
- [ ] Calculate precision, recall, and F1-score.
- [ ] Generate a confusion matrix.
- [ ] Measure inference latency.
- [ ] Document the final evaluation results.
- [ ] Verify that the class indices match the dataset labels.
- [ ] Verify that training and inference use identical preprocessing.
- [ ] Complete the five-seed evaluation proposed in Milestone 2.

**Note:** The validation accuracy reported in Milestone 2
must not be confused with the test accuracy of the deployed model.

---

## 3. User Interface

**Priority: HIGH**

### Functional Improvements

- [ ] Review the Streamlit interface design.
- [ ] Improve the visual presentation of classification results.
- [ ] Add a short description for each predicted class.
- [ ] Verify that inconclusive results are handled correctly.
- [ ] Verify that users can upload multiple images consecutively.
- [ ] Improve error messages where necessary.
- [ ] Verify that the preliminary diagnosis disclaimer is displayed.
- [ ] Review interface accessibility and usability.

### Image Validation

- [ ] Test valid JPEG images.
- [ ] Test valid PNG images.
- [ ] Reject unsupported formats.
- [ ] Reject corrupted images.
- [ ] Reject images larger than 10 MB.
- [ ] Reject images smaller than 224 x 224 pixels.
- [ ] Accept images with exactly 224 x 224 pixels.
- [ ] Reject invalid files renamed with a supported extension.

---

## 4. Docker Configuration

**Priority: HIGH**

### Configuration

- [ ] Verify the final Docker image name:
      `group11-mobilenetv3:1.0`
- [ ] Verify that `compose.yaml` uses the correct image name.
- [ ] Test execution using Docker Compose.
- [ ] Verify that all dependencies are installed correctly.
- [ ] Verify that the trained model is included in the image.
- [ ] Verify that the application runs without GPU acceleration.
- [ ] Verify that inference works without Internet access.
- [ ] Remove unnecessary dependencies from the Docker image.
- [ ] Review `.dockerignore`.
- [ ] Check the final Docker image size.
- [ ] Rebuild the image after the final code changes.

### Docker Commands

Build the image:

```bash
docker build -t group11-mobilenetv3:1.0 .
```

Run the container:

```bash
docker run --rm -p 8501:8501 group11-mobilenetv3:1.0
```

Alternatively, use Docker Compose:

```bash
docker compose up --build -d
```

Stop Docker Compose:

```bash
docker compose down
```

---

## 5. Cross-Platform Compatibility

**Priority: CRITICAL**

The application must be tested on six different laptops.

### Group 11

- [x] Laptop 1: Ubuntu Linux (initial Docker execution).
- [ ] Laptop 2: Pending verification.
- [ ] Laptop 3: Pending verification.

### Assigned Group

- [ ] Laptop 4: Pending verification.
- [ ] Laptop 5: Pending verification.
- [ ] Laptop 6: Pending verification.

### Verification Procedure

For each laptop:

- [ ] Clone the repository.
- [ ] Verify Docker installation.
- [ ] Check the operating system and CPU architecture.
- [ ] Build the Docker image.
- [ ] Start the container.
- [ ] Open the Streamlit interface.
- [ ] Upload a valid image.
- [ ] Obtain a classification result.
- [ ] Verify the displayed confidence scores.
- [ ] Stop the container successfully.
- [ ] Record the test result.

### Compatibility

- [ ] Verify execution on Linux.
- [ ] Verify execution on Windows using Docker Desktop.
- [ ] Check whether ARM64 support is required.
- [ ] Document any compatibility limitations.

---

## 6. Functional Testing

**Priority: HIGH**

### Model Inference

- [ ] Verify that the model produces exactly three outputs.
- [ ] Verify that probabilities are between 0 and 1.
- [ ] Verify that probabilities sum to 1 (tolerance: 0.001).
- [ ] Verify that the predicted class matches the highest probability.
- [ ] Verify that repeated predictions are consistent.
- [ ] Verify that confidence below 70% produces an inconclusive result.

### User Interface

- [ ] Verify image preview functionality.
- [ ] Verify predicted class visualization.
- [ ] Verify confidence percentage visualization.
- [ ] Verify probability distribution visualization.
- [ ] Verify error handling.
- [ ] Verify consecutive image submissions.
- [ ] Verify that errors do not display invalid predictions.

### Automated Tests

- [ ] Create a `tests/` directory.
- [ ] Implement image validation tests.
- [ ] Implement preprocessing tests.
- [ ] Implement inference tests.
- [ ] Implement model loading tests.
- [ ] Execute all automated tests.
- [ ] Document the test results.

---

## 7. Performance Testing

**Priority: MEDIUM**

The original system requirements establish performance targets
for model inference and application response time.

- [ ] Measure CPU inference latency.
- [ ] Verify inference below 3 seconds with five concurrent users.
- [ ] Measure end-to-end response time.
- [ ] Verify that 95% of requests complete within 5 seconds.
- [ ] Measure CPU and memory consumption.
- [ ] Compare performance across different laptops.
- [ ] Document the hardware used for testing.

---

## 8. Repository Preparation

**Priority: HIGH**

### Required Files

- [ ] Verify `app/main.py`.
- [ ] Verify `app/interface.py`.
- [ ] Verify `app/inference.py`.
- [ ] Verify `app/__init__.py`.
- [ ] Verify `training/train.py`.
- [ ] Verify `models/best_model.pth`.
- [ ] Verify `Dockerfile`.
- [ ] Verify `.dockerignore`.
- [ ] Verify `compose.yaml`.
- [ ] Verify `requirements.txt`.
- [ ] Verify `README.md`.
- [ ] Verify `TODO.md`.
- [ ] Include the training dataset or retrieval instructions.
- [ ] Include all necessary resources for reproducing the training.

### Repository Cleanup

- [ ] Create or review `.gitignore`.
- [ ] Exclude `.venv/`.
- [ ] Exclude `__pycache__/`.
- [ ] Exclude temporary files.
- [ ] Remove unused scripts.
- [ ] Remove debugging code.
- [ ] Remove obsolete configurations.
- [ ] Verify that no credentials are committed.
- [ ] Verify that the model checkpoint is included.
- [ ] Review dataset and model licensing requirements.

---

## 9. Documentation

**Priority: HIGH**

### README.md

- [x] Write the project description.
- [x] Document the technologies used.
- [x] Document the repository structure.
- [x] Document Linux installation.
- [x] Document Windows installation.
- [x] Document Docker execution.
- [x] Explain the inference pipeline.
- [x] Document the training procedure.

### Pending Documentation

- [ ] Replace placeholder repository URLs.
- [ ] Verify that all README commands work.
- [ ] Update the README after final changes.
- [ ] Document supported operating systems.
- [ ] Document the final evaluation results.
- [ ] Add screenshots of the interface.
- [ ] Document known limitations.
- [ ] Verify that a new user can follow the README independently.

---

## 10. Final Demonstration

**Priority: CRITICAL**

The final demonstration will evaluate the application on two
laptops selected by the professor.

### Preparation

- [ ] Verify the application on all six laptops.
- [ ] Prepare example images for the three classes.
- [ ] Prepare invalid images to demonstrate error handling.
- [ ] Verify that Docker builds from a fresh repository clone.
- [ ] Verify that the application starts without additional configuration.
- [ ] Prepare a short explanation of the Docker architecture.
- [ ] Prepare a short explanation of the inference pipeline.
- [ ] Ensure all group members know how to execute the application.

### Demonstration

- [ ] Start Docker.
- [ ] Launch the container.
- [ ] Open the Streamlit interface.
- [ ] Upload an image.
- [ ] Display the classification result.
- [ ] Explain the confidence scores.
- [ ] Demonstrate error handling.
- [ ] Stop the container.

---

## 11. Final Submission

**Priority: CRITICAL**

**Deadline: January 8, 2027 - 14:00**

- [ ] Complete all critical tasks.
- [ ] Resolve outstanding errors.
- [ ] Verify the final Docker image.
- [ ] Verify compatibility on all six laptops.
- [ ] Verify that all required files are included.
- [ ] Verify the final README.
- [ ] Push the final version to the remote repository.
- [ ] Verify that the repository is accessible to the professor.
- [ ] Prepare the Moodle submission containing only the repository URL.
- [ ] Submit before the deadline.

---

## 12. Final Acceptance Criteria

The project is ready for submission when:

- [ ] The repository contains the complete application.
- [ ] Docker builds successfully from a fresh clone.
- [ ] The application runs without requiring local Python installation.
- [ ] MobileNetV3 loads the trained checkpoint correctly.
- [ ] Valid images produce classification results.
- [ ] Invalid images produce appropriate error messages.
- [ ] The application works on all six required laptops.
- [ ] The README contains complete execution instructions.
- [ ] The final repository is accessible.
- [ ] The Moodle submission contains the correct repository link.

---

## 13. Recommended Task Order

1. Finalize the Streamlit interface.
2. Implement automated functional tests.
3. Evaluate the trained model on the independent test set.
4. Verify Docker Compose.
5. Test Docker on Windows and the remaining laptops.
6. Clean and finalize the repository.
7. Review and update the README.
8. Perform the final demonstration rehearsal.
9. Submit the repository link.

---

**Project:** Group11-MobileNetV3  
**Status:** Functional prototype completed; final verification pending.