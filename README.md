# 🎮 Game & Grade

![Game & Grade Landing Page](screenshots/landing-page.png)

### Gaming Meets Machine Learning

An end-to-end Machine Learning and Generative AI platform exploring the relationship between gaming habits, student lifestyles, and academic performance.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-000000?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Ollama](https://img.shields.io/badge/Ollama-Local%20AI-black)
![Three.js](https://img.shields.io/badge/Three.js-3D%20Visualization-black?logo=threedotjs)
![Status](https://img.shields.io/badge/Status-Academic%20Project-E76F91)

---

## Overview

Game & Grade combines Machine Learning, predictive modeling,
interactive simulations, and Generative AI to investigate
the relationship between gaming habits, student lifestyles,
and academic performance.

The project transforms traditional Machine Learning experiments
into an interactive and educational experience through a
gaming-inspired dashboard.


![Dashboard Overview](screenshots/overview.png)

## Table of Contents

- [Key Features](#key-features)
- [Dataset](#dataset)
- [Machine Learning Methodology](#machine-learning-methodology)
- [Experimental Results](#experimental-results)
- [Interactive Dashboard](#interactive-dashboard)
- [Generative AI and RAG](#generative-ai-and-rag)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Authors](#authors)

---

## Key Features

- Exploratory Data Analysis (EDA)
- Data cleaning and preprocessing
- Feature selection and hyperparameter optimization
- Academic performance classification
- Academic grade prediction
- Student behavioral clustering
- Interactive 3D Machine Learning visualizations
- Personalized academic simulations
- Persistent simulation history using SQLite
- Scenario comparison and feature sensitivity analysis
- Local RAG-powered AI chatbot
- Five specialized AI assistance modes
- Interactive voice narration and browser-based dictation

---

## Dataset

The project uses the **Gaming vs Academic Performance** dataset available on Kaggle.

| Characteristic | Value |
|---|---:|
| Original observations | 8,000 |
| Original variables | 14 |
| Missing values | 0 |
| Observations after preprocessing | 7,761 |
| Target variable | Academic grade |

The dataset includes information about:

- Gaming duration and preferred gaming genre
- Daily study hours
- Sleep duration
- Attendance
- Stress levels
- Gaming addiction scores
- Social activity
- Device usage
- Reaction time
- Student demographics
- Academic grades

### Data Preprocessing

The preprocessing stage includes:

- Removal of invalid academic grades
- Removal of negative addiction scores
- Numerical feature standardization
- Categorical feature encoding
- Feature selection
- Preparation of training and testing datasets

[Original dataset on Kaggle](https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance)

[Dataset documentation](data/README.md)

---

## Machine Learning Methodology

The project implements three complementary Machine Learning approaches.

### Classification — Supervised Learning

Prediction of three academic performance levels.

| Academic Level | Grade Range |
|---|---|
| Low | Below 50 |
| Medium | 50 to below 75 |
| High | 75 and above |

Implemented algorithms:

- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- Multi-Layer Perceptron (MLP)

The experimental protocol includes:

- Stratified 75/25 train-test split
- Four-fold cross-validation
- Feature selection
- Preprocessing pipelines
- Grid Search hyperparameter optimization
- Evaluation using macro F1-score, accuracy, precision and recall

### Regression — Supervised Learning

Linear Regression is used to estimate continuous academic grades based on student characteristics and behavioral habits.

Evaluation metrics:

- Coefficient of determination (R²)
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

### Clustering — Unsupervised Learning

Implemented algorithms:

- K-Means
- Agglomerative Hierarchical Clustering (AHC / CAH)

These algorithms identify student behavioral profiles without using academic grades as clustering features.

Evaluation metrics:

- Silhouette Score
- Davies-Bouldin Index

---

## Experimental Results

### Classification

| Model | Optimized CV Macro F1-score | Test Macro F1-score |
|---|---:|---:|
| KNN | 83.06% | 83.02% |
| SVM | 87.50% | 86.58% |
| MLP | **87.66%** | 86.21% |

The MLP was selected based on its highest cross-validation macro F1-score.

### Selected Classification Model — MLP

| Characteristic | Value |
|---|---|
| Hidden layers | 1 |
| Hidden neurons | 20 |
| Activation function | ReLU |
| Cross-validation folds | 4 |
| CV macro F1-score | 87.66% |
| Test macro F1-score | 86.21% |
| Test accuracy | 86.04% |

Although SVM achieved a slightly higher test macro F1-score, MLP was retained according to the cross-validation model selection criterion.

### Regression

| Metric | Result |
|---|---:|
| R² | 0.9097 |
| MAE | 5.1973 |
| RMSE | 6.5427 |

The regression model explains approximately 90.97% of the variance in academic grades on the test dataset.

### Clustering

| Algorithm | Silhouette Score | Davies-Bouldin Index |
|---|---:|---:|
| K-Means | **0.2105** | **1.7668** |
| Hierarchical Clustering | 0.1866 | 1.8929 |

K-Means achieved better results according to both clustering evaluation metrics.

Two behavioral profiles were identified using K-Means.

| Characteristic | Intensive Gaming | Moderate Gaming |
|---|---:|---:|
| Cluster | 0 | 1 |
| Students | 3,966 | 3,795 |
| Population percentage | 51.1% | 48.9% |
| Daily gaming hours | 6.04 | 2.18 |
| Daily study hours | 5.34 | 5.45 |
| Daily sleep hours | 6.48 | 6.45 |
| Attendance (%) | 79.77 | 79.84 |
| Addiction score | 14.06 | 5.97 |
| Average academic grade | 54.97 | 76.09 |

These results indicate statistical associations rather than causal relationships. The relatively low silhouette scores also indicate weak separation between behavioral profiles.

---

## Interactive Dashboard

Game & Grade provides a gaming-inspired interface designed to make Machine Learning accessible, engaging, and interactive.

The platform consists of six main modules.

### 1. Overview

The Overview provides access to the main indicators, dataset statistics, and six Machine Learning experiences.

### 2. Data Explorer

The Data Explorer allows users to investigate student habits and academic performance through interactive statistical visualizations.

Features:

- Dataset statistics
- Academic grade distribution
- Interactive scatter plots
- Pearson correlation analysis
- Academic performance distribution
- Exploration of behavioral variables

![Data Explorer](screenshots/data-explorer.png)

### 3. ML Lab

The ML Lab transforms Machine Learning algorithms into immersive and interactive educational experiences.

![ML Lab](screenshots/ml-lab.png)

Each experiment provides interactive visualizations, algorithm-specific controls, reference evaluation metrics, camera navigation, and voice narration.

#### Interactive 3D Machine Learning Experiments

| K-Nearest Neighbors | Support Vector Machine |
|:---:|:---:|
| ![KNN Experiment](screenshots/ml-knn.png) | ![SVM Experiment](screenshots/ml-svm.png) |
| Nearest-neighbor identification and classification | Support vectors and nonlinear decision boundaries |

| Multi-Layer Perceptron | K-Means |
|:---:|:---:|
| ![MLP Experiment](screenshots/ml-mlp.png) | ![K-Means Experiment](screenshots/ml-kmeans.png) |
| Neural network layers and forward propagation | Cluster assignment and centroid evolution |

| Hierarchical Clustering | Linear Regression |
|:---:|:---:|
| ![CAH Experiment](screenshots/ml-cah.png) | ![Regression Experiment](screenshots/ml-regression.png) |
| Hierarchical merging using Ward's method | Cost surface and optimization trajectory |

The 3D experiments are educational demonstrations. The reference performance metrics displayed in the dashboard originate from the Machine Learning notebook and do not necessarily represent the current interactive experiment.

### 4. Simulator

The Simulator allows users to modify student characteristics and generate personalized academic performance estimates using trained Machine Learning models.

The simulator provides:

- Estimated academic grade
- Predicted academic performance level
- Assigned behavioral cluster
- Automatic simulation storage

![Academic Performance Simulator](screenshots/simulator.png)

#### Example Simulation

| Input | Value |
|---|---|
| Age | 22 |
| Gender | Female |
| Daily gaming hours | 2 |
| Daily study hours | 7 |
| Daily sleep hours | 8 |
| Attendance | 95% |
| Gaming genre | RPG |
| Social activity | 3.5 |
| Device usage | 4 |
| Reaction time | 280 ms |
| Addiction score | 3 |
| Stress level | Low |

#### Model Predictions

| Output | Prediction |
|---|---|
| Estimated academic grade | 94.6 / 100 |
| Academic performance level | High |
| Behavioral cluster | 1 — Moderate Gaming |

This example represents a demonstration profile. Predictions are statistical estimates, not guaranteed academic outcomes.

### 5. Player Profiles

The Player Profiles module presents the behavioral groups identified through unsupervised learning.

Users can explore average gaming habits, study duration, sleep, attendance, addiction scores, and academic performance for each cluster.

![Player Profiles](screenshots/player-profiles.png)

#### Simulation History

The application uses SQLite to store simulation inputs and prediction results.

Stored information includes:

- Student characteristics
- Simulation date
- Estimated academic grade
- Predicted academic performance level
- Assigned behavioral cluster

![Simulation History](screenshots/simulation-history.png)

### 6. Game Companion

Game Companion is a locally hosted AI assistant designed to support Machine Learning education, project analysis, and academic simulations.

![Game Companion](screenshots/game-companion.png)

The assistant can explain Machine Learning concepts, interpret simulation results, discuss experimental findings, and provide academic recommendations.

---

## Generative AI and RAG

Game Companion integrates a locally hosted Large Language Model (LLM) through Ollama and uses Retrieval-Augmented Generation (RAG) to provide context-aware responses.

### AI Architecture

```text
User Question
      |
      v
Game Companion Interface
      |
      v
Flask Backend
      |
      v
Context Retrieval
(TF-IDF + Cosine Similarity)
      |
      v
Relevant Context + User Question
      |
      v
Ollama Local API
      |
      v
Qwen 2.5 — 3B
      |
      v
Generated Response
```

### AI Configuration

| Component | Technology |
|---|---|
| Language model | Qwen 2.5 — 3B |
| Model runtime | Ollama |
| Retrieval technique | RAG |
| Document representation | TF-IDF |
| Similarity metric | Cosine Similarity |
| API | Local Ollama API |
| Context | Retrieved documents and optional simulation data |
| Execution | Local |

### Specialized AI Modes

| Mode | Purpose |
|---|---|
| Professor | Explain Machine Learning algorithms and mathematical concepts |
| Data Scientist | Analyze statistics, correlations, and model performance |
| Academic Coach | Interpret student profiles and provide academic recommendations |
| Project Defense | Prepare for academic presentations and jury questions |
| Research | Explore scientific methodology, limitations, and future improvements |

The chatbot complements the trained Machine Learning models rather than replacing them.

Academic predictions are generated by the trained Machine Learning models. The LLM provides explanations and conversational assistance.

AI-generated responses may contain inaccuracies and should be verified against the original experimental results.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Languages | Python, JavaScript |
| Machine Learning | Scikit-learn, SciPy |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| 3D Visualization | Three.js, WebGL |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Generative AI | Qwen 2.5, Ollama |
| Information Retrieval | RAG, TF-IDF, Cosine Similarity |
| Development Environment | PyCharm, Jupyter Notebook |
| Environment Management | Conda |
| Version Control | Git, GitHub |

---

## Project Structure

```text
GameAndGrade/
├── dashboard/
│   ├── animations/
│   │   └── scene.html
│   ├── nexus/
│   │   ├── __init__.py
│   │   ├── core.py
│   │   ├── legacy.py
│   │   └── pages.json
│   ├── static/
│   │   ├── app.js
│   │   ├── index.html
│   │   ├── style.css
│   │   └── sunset.jpg
│   ├── app.py
│   ├── engine.py
│   ├── requirements.txt
│   └── README.md
├── data/
│   ├── profils_clusters.csv
│   └── README.md
├── figures/
├── models/
├── notebooks/
│   └── GameAndGrade_ML.ipynb
├── screenshots/
│   ├── landing-page.png
│   ├── overview.png
│   ├── data-explorer.png
│   ├── ml-lab.png
│   ├── ml-knn.png
│   ├── ml-svm.png
│   ├── ml-mlp.png
│   ├── ml-kmeans.png
│   ├── ml-cah.png
│   ├── ml-regression.png
│   ├── simulator.png
│   ├── player-profiles.png
│   ├── simulation-history.png
│   └── game-companion.png
├── src/
│   ├── __init__.py
│   ├── classification.py
│   ├── clustering.py
│   ├── data_exploration.py
│   ├── data_loader.py
│   ├── data_preprocessing.py
│   ├── data_visualization.py
│   ├── evaluation.py
│   ├── feature_selection.py
│   ├── hyperparameter_tuning.py
│   ├── model_storage.py
│   ├── preprocessing.py
│   └── regression.py
├── .gitignore
├── requirements.txt
└── README.md
```

### Additional Documentation

- [Dashboard Documentation](dashboard/README.md)
- [Dataset Documentation](data/README.md)
- [Machine Learning Notebook](notebooks/GameAndGrade_ML.ipynb)

---

## Installation

### Prerequisites

- Python 3.11
- Git
- Conda
- Ollama for the AI chatbot
- A modern browser supporting WebGL
- Internet access for external frontend libraries

### 1. Clone the repository

```bash
git clone https://github.com/salimafourati/GameAndGrade.git
cd GameAndGrade
```

### 2. Create a Python environment

```bash
conda create -n gamegrade python=3.11
conda activate gamegrade
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the dataset

Download the original dataset from Kaggle:

https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance

Place the following file inside the `data/` directory:

```text
Gaming_Academic_Performance_updated.csv
```

The original dataset is not included in the repository.

### 5. Run the Machine Learning notebook

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```text
notebooks/GameAndGrade_ML.ipynb
```

Run the notebook cells in order to reproduce the Machine Learning experiments and generate the required derived datasets and model artifacts.

### 6. Configure the local AI assistant

Download and install Ollama:

https://ollama.com

Download the default language model:

```bash
ollama pull qwen2.5:3b
```

Verify the installation:

```bash
ollama list
```

If Ollama is not already running, start it in a separate terminal:

```bash
ollama serve
```

The default local API is available at:

```text
http://127.0.0.1:11434
```

Ollama is required for Game Companion but is not required for the traditional Machine Learning experiments.

### 7. Launch the dashboard

From the project root directory:

```bash
python dashboard/app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

The application runs locally using the Flask development server.

---

## Reproducibility and Data Management

The repository includes:

- Modular Machine Learning source code
- Jupyter Notebook experiments
- Trained model artifacts
- Statistical visualizations
- Dashboard implementation
- Dataset documentation
- Application screenshots

The original dataset, local simulation database, third-party PDF documents, and optional background music are excluded from the repository.

The original dataset must be downloaded separately, and any required derived datasets can be regenerated using the notebook.

The chatbot's document-based retrieval capabilities depend on the available knowledge base.

---

## Limitations

- The experiments rely on a single dataset.
- Statistical associations do not establish causality.
- Clustering results indicate relatively weak separation between behavioral profiles.
- Generalization to other student populations requires further validation.
- Academic predictions are estimates rather than guaranteed outcomes.
- Interactive 3D experiments are educational demonstrations and may differ from the notebook experiments.
- AI-generated responses may contain inaccuracies or irrelevant information.
- The chatbot's performance depends on the language model and retrieved context.
- The application is designed primarily for local academic and educational use.

---

## Future Improvements

- External dataset validation
- Explainable AI using SHAP
- Advanced predictive models
- Improved RAG retrieval and context grounding
- Automated chatbot response evaluation
- More detailed personalized academic recommendations
- Enhanced interactive visualizations
- Improved dashboard responsiveness
- Automated testing and continuous integration
- Cloud deployment

---

## Development Approach

Game & Grade is an academic Machine Learning project extended into an interactive AI-powered platform.

The project combines theoretical Machine Learning concepts, experimental evaluation, software development, and interactive visualization.

AI-assisted development tools were used to support the implementation of the dashboard, backend, and LLM-powered chatbot.

---

## Authors

### Salima Fourati

[GitHub Profile](https://github.com/salimafourati)

### Rahma Saidi

Computer Science — LSI 3  
Faculty of Sciences of Sfax (FSS)  
University of Sfax, Tunisia  
Academic Year 2026–2027

---

## Acknowledgments

- The original dataset creator, aiexplorer77.
- The open-source Machine Learning community.
- The open-source Generative AI community.
- The developers and contributors of the libraries and frameworks used in this project.

---

<p align="center">
  <strong>GAME & GRADE</strong><br>
  Gaming Meets Machine Learning<br><br>
  Play · Learn · Predict
</p>
