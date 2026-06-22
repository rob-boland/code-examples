# MLops Pipeline with MLFlow

This module demonstrates a basic MLops pipeline using MLFlow for experiment tracking, model management, and reproducibility. The code includes scripts for training and logging KMeans clustering models, as well as utilities for running and monitoring MLFlow experiments.

---

## Features

- **MLFlow Tracking:**  
  Automatically logs parameters, metrics, and artifacts for each experiment run.
- **KMeans Clustering:**  
  Trains KMeans models on input data and logs the results to MLFlow.
- **Experiment Management:**  
  Easily compare multiple runs, view model details, and track experiment history.
- **Reproducibility:**  
  All runs are tracked and can be reproduced or compared using the MLFlow UI.

---

## Project Structure

```
kmeans/
├── train_kmeans.py        # Script to train and log KMeans models with MLFlow
├── requirements.txt       # Python dependencies
```

---

## Usage

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the MLFlow server:**
   ```bash
   mlflow server --host localhost --port 8080
   ```
   This will launch the MLFlow tracking UI at [http://localhost:8080](http://localhost:8080) by default.

3. **Run the training script:**
   ```bash
   python train_kmeans.py
   ```
   Each run will be logged to MLFlow with parameters, metrics, and model artifacts.

4. **View experiment results:**  
   Open the MLFlow UI in your browser to explore runs, compare metrics, and review model details.

---

## Screenshots

### MLFlow Server with Multiple Runs
![MLFlow Cluster Runs](cluster_run.png)
*The MLFlow UI showing multiple experiment runs for KMeans clustering.*

### Latest Successful Run Details (kmeans v2)
![Run Details](cluster_details.png)
*Details of the latest successful run, including parameters, metrics, and artifacts for kmeans v2.*

### Latest Successful Model Details (kmeans v2)
![Model Details](model_details.png)
*Model artifact and metadata for the latest model, kmeans v2.*

---

## Notes

- All experiment metadata and artifacts are stored and versioned by MLFlow.