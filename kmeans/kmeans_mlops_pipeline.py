"""Code to implement module 9 assignment. Performs text processing on program names
in order to group them by appropriate program group"""

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

import mlflow.sklearn

APPLICANT_DATA_PATH = r"module_11/applicant_data_SM.json"

applicant_df = pd.read_json(APPLICANT_DATA_PATH)

# MLFlow parameters per assignment instructions
params = {
    "max_iter": 500,
    "n_clusters": 25,
    "n_init": 5,
    "random_state": 42
}

tags = {
    "project_name": "Module 11"
}

mlflow.set_tracking_uri("http://localhost:8080")
mlflow.set_experiment(experiment_name="KMeans Module 11")

# Remove all rows where there is no program name
mask = applicant_df.loc[:, "program_name"].isnull()
applicant_df = applicant_df[~mask]

# Reset index in case rows were removed
applicant_df.reset_index()

# Vectorize program names by Term Frequency - Inverse Document Frequency
tfidf = TfidfVectorizer()
vectorized_programs = tfidf.fit_transform(applicant_df["program_name"])

# Use Principal Component Analysis to reduce matrix to 2 columns:
pca = PCA(n_components=2)
pca_programs = pca.fit_transform(vectorized_programs)

# Begin MLFow with tags
with mlflow.start_run(run_name="KMeans"):
    mlflow.set_tags(tags)

    # Fit kmeans model to Program names post-PCA
    kmeans = KMeans(**params)
    kmeans.fit(pca_programs)

    # Log parameters, metrics, model, and code artifacts
    mlflow.log_params(params=params)
    mlflow.log_metric("inertia", kmeans.inertia_)
    mlflow.sklearn.log_model(sk_model=kmeans, registered_model_name="KMeans")
    mlflow.log_artifact(local_path="./module_11/kmeans.py", artifact_path="code")
