# code-examples

This repository contains three small data-science/code examples used for learning and demonstrations.

**Projects Included**

- **`kmeans/`**: A small K-Means clustering example and simple MLOps pipeline. See the project README for details: [kmeans/README.md](kmeans/README.md#L1).
- **`Analytical Assignment.ipynb`**: A Jupyter notebook with an analytical data-exploration assignment. Open it in Jupyter or VS Code to view the analysis and visualizations: [Analytical Assignment.ipynb](Analytical%20Assignment.ipynb).
- **`Stats Assignment.ipynb`**: A Jupyter notebook focused on statistical analysis and tests. Open in Jupyter or VS Code: [Stats Assignment.ipynb](Stats%20Assignment.ipynb).

**Quick start**

1. Create a Python virtual environment and activate it:

```
python -m venv .venv
.venv\Scripts\Activate.ps1    # PowerShell (Windows)
# or .venv\Scripts\activate.bat for cmd
# or source .venv/bin/activate for macOS/Linux
```

2. Install requirements for the `kmeans` example (if you plan to run it):

```
pip install -r kmeans/requirements.txt
```

3. Open either notebook in Jupyter or VS Code's notebook viewer to run the assignments.

**kmeans/ notes**

- Pipeline entry: [kmeans/kmeans_mlops_pipeline.py](kmeans/kmeans_mlops_pipeline.py#L1)
- Example dataset: [kmeans/applicant_data_SM.json](kmeans/applicant_data_SM.json#L1)
- Requirements: [kmeans/requirements.txt](kmeans/requirements.txt#L1)
- The `kmeans/README.md` contains runnable examples and more details.

**Notebooks**

- `Analytical Assignment.ipynb`: Exploratory data analysis, visualization examples and narrative write-up. Best viewed interactively.
- `Stats Assignment.ipynb`: Focuses on hypothesis testing, distributions, and statistical summaries with runnable cells.

**Contributing**

Feel free to open issues or pull requests if you want to add tests, cleaned data, or runnable scripts that reproduce the notebook analyses.

**License**

See the repository `LICENSE` file for license details.
