\# 🎮 Game \& Grade



\### Gaming Meets Machine Learning



An end-to-end Machine Learning and Generative AI platform exploring the relationship between gaming habits, student lifestyles, and academic performance.



\## Overview



Game \& Grade combines data science, predictive modeling, interactive simulations, and artificial intelligence to investigate how gaming and everyday habits are associated with students' academic performance.



The project transforms traditional Machine Learning experiments into an interactive and educational experience through a gaming-inspired dashboard.



\## Key Features



\- Exploratory Data Analysis (EDA)

\- Data cleaning and preprocessing

\- Feature selection and hyperparameter optimization

\- Academic performance classification

\- Academic grade prediction

\- Student behavioral clustering

\- Interactive 3D algorithm visualizations

\- Personalized academic simulations

\- Simulation history and scenario comparison

\- Local RAG-powered AI chatbot



\## Dataset



The project uses the \*\*Gaming vs Academic Performance\*\* dataset available on Kaggle.



| Characteristic | Value |

|---|---:|

| Original observations | 8,000 |

| Original variables | 14 |

| Observations after preprocessing | 7,761 |



The dataset includes gaming habits, study hours, sleep duration, attendance, stress levels, addiction scores, and academic grades.



\[Original dataset on Kaggle](https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance)



\## Machine Learning Methodology



The project implements three complementary Machine Learning approaches.



\### Classification — Supervised Learning



Prediction of three academic performance levels: Low, Medium, and High.



\- K-Nearest Neighbors (KNN)

\- Support Vector Machine (SVM)

\- Multi-Layer Perceptron (MLP)



The experimental protocol includes a stratified 75/25 train-test split, four-fold cross-validation, feature selection, preprocessing pipelines, and Grid Search optimization.



\### Regression — Supervised Learning



Linear Regression is used to estimate continuous academic grades based on student characteristics and behavioral habits.



\### Clustering — Unsupervised Learning



\- K-Means

\- Agglomerative Hierarchical Clustering (AHC)



These algorithms identify behavioral profiles without using academic grades as clustering features.



\## Experimental Results



\### Classification



| Model | Optimized CV F1-score | Test F1-score |

|---|---:|---:|

| KNN | 83.06% | 83.02% |

| SVM | 87.50% | 86.58% |

| MLP | 87.66% | 86.21% |



The MLP was selected based on its highest cross-validation macro F1-score.



\- Test accuracy: \*\*86.04%\*\*

\- Cross-validation macro F1-score: \*\*87.66%\*\*



\### Regression



| Metric | Result |

|---|---:|

| R² | 0.9097 |

| MAE | 5.1973 |

| RMSE | 6.5427 |



\### Clustering



| Algorithm | Silhouette Score | Davies-Bouldin Index |

|---|---:|---:|

| K-Means | 0.2105 | 1.7668 |

| Hierarchical Clustering | 0.1866 | 1.8929 |



Two behavioral profiles were identified using K-Means.



| Characteristic | Intensive Gaming | Moderate Gaming |

|---|---:|---:|

| Students | 3,966 | 3,795 |

| Daily gaming hours | 6.04 | 2.18 |

| Daily study hours | 5.34 | 5.45 |

| Addiction score | 14.06 | 5.97 |

| Average academic grade | 54.97 | 76.09 |



These results indicate associations rather than causal relationships.



\## Interactive Dashboard



The platform provides a gaming-inspired interface designed to make Machine Learning accessible, engaging, and interactive.



\### Overview



Explore the main indicators and experimental results.



\### Data Explorer



Discover dataset characteristics, statistical distributions, and correlations.



\### ML Lab



Explore six Machine Learning algorithms through interactive 3D educational visualizations.



\### Simulator



Modify student characteristics and obtain estimated academic grades, predicted performance levels, and behavioral profiles.



\### Player Profiles



Explore and compare the behavioral groups identified through clustering.



\### Game Companion



Interact with a local AI chatbot dedicated to Machine Learning education, data analysis, academic simulations, and research.



\## Generative AI \& RAG



Game Companion integrates a locally hosted Qwen language model through Ollama and uses Retrieval-Augmented Generation (RAG) to provide context-aware responses.



It offers five specialized modes:



\- Professor

\- Data Scientist

\- Academic Coach

\- Project Defense

\- Research



The chatbot complements the trained Machine Learning models rather than replacing them.



\## Technology Stack



| Category | Technologies |

|---|---|

| Programming | Python, JavaScript |

| Machine Learning | Scikit-learn, SciPy |

| Data Analysis | Pandas, NumPy |

| Data Visualization | Matplotlib, Seaborn |

| Backend | Flask |

| Frontend | HTML, CSS, JavaScript |

| Database | SQLite |

| Generative AI | Qwen, Ollama, RAG |

| Development | PyCharm, Jupyter Notebook |

| Version Control | Git, GitHub |



\## Project Structure



```text

GameAndGrade/

├── dashboard/       # Interactive web application

├── data/            # Dataset documentation and analysis outputs

├── figures/         # Statistical visualizations

├── models/          # Trained Machine Learning models

├── notebooks/       # Machine Learning experiments

├── src/             # Modular Python source code

├── .gitignore

├── requirements.txt

└── README.md

```



\## Installation



\### 1. Clone the repository



```bash

git clone https://github.com/salimafourati/GameAndGrade.git

cd GameAndGrade

```



\### 2. Create a Python environment



```bash

conda create -n gamegrade python=3.11

conda activate gamegrade

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Download the dataset



Download the original dataset from Kaggle and place `Gaming\_Academic\_Performance\_updated.csv` inside the `data/` directory.



Generate any required derived datasets by running the Machine Learning notebook.



\### 5. Launch the dashboard



```bash

python dashboard/app.py

```



Open the application at:



http://localhost:5000



\### 6. Enable the AI chatbot



Install Ollama from https://ollama.com and download the Qwen model required by the application configuration.



\## Limitations



\- The experiments rely on a single dataset.

\- Statistical associations do not establish causality.

\- Clustering results indicate relatively weak separation between behavioral profiles.

\- Generalization to other student populations requires further validation.

\- AI-generated responses may contain inaccuracies.



\## Future Improvements



\- External dataset validation

\- Explainable AI using SHAP

\- Advanced predictive models

\- Improved RAG retrieval and response evaluation

\- Cloud deployment

\- Personalized academic recommendations



\## Development Approach



Game \& Grade is an academic Machine Learning project extended into an interactive AI-powered platform.



AI-assisted development tools were used to support the implementation of the dashboard, backend, and LLM-powered chatbot.



\## Authors



\*\*Salima Fourati\*\*  

\*\*Rahma Saidi\*\*



Computer Science — LSI 3  

Faculty of Sciences of Sfax (FSS)  

University of Sfax, Tunisia  

Academic Year 2026–2027



\## Acknowledgments



\- The original dataset creator, aiexplorer77.

\- The open-source Machine Learning and Generative AI communities.



\---





