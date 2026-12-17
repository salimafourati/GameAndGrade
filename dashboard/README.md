# \# Game \& Grade — Interactive Dashboard

# 

# \## Overview

# 

# An interactive Machine Learning and Generative AI platform

# combining predictive analytics, immersive 3D visualizations,

# academic simulations, and intelligent assistance.

# 

# \## Main Features

# 

# | Module | Description |

# |---|---|

# | Overview | Key indicators and experimental results |

# | Data Explorer | Statistical analysis and correlations |

# | ML Lab | Six interactive 3D algorithm visualizations |

# | Simulator | Academic predictions and scenario comparison |

# | Player Profiles | Student behavioral clustering |

# | Game Companion | Local RAG-powered AI chatbot |

# 

# \## Machine Learning Lab

# 

# Explore six Machine Learning algorithms through interactive

# 3D visualizations and step-by-step voice explanations:

# 

# \- K-Nearest Neighbors (KNN)

# \- Support Vector Machine (SVM)

# \- Multi-Layer Perceptron (MLP)

# \- K-Means Clustering

# \- Agglomerative Hierarchical Clustering

# \- Linear Regression

# 

# The educational 3D experiments are distinct from the

# final trained models evaluated in the notebook.

# 

# \## Game Companion

# 

# Game Companion is a local AI chatbot powered by

# Qwen2.5:3b through Ollama.

# 

# It uses Retrieval-Augmented Generation (RAG) based on

# TF-IDF and cosine similarity.

# 

# \### Specialized Modes

# 

# \- Professor

# \- Data Scientist

# \- Academic Coach

# \- Project Defense

# \- Research

# 

# \### Model Configuration

# 

# | Parameter | Value |

# |---|---|

# | Language model | Qwen2.5:3b |

# | Runtime | Ollama |

# | Temperature | 0.2 |

# | Context window | 4096 tokens |

# | Maximum output | 1024 tokens |

# | Conversation history | Last 4 messages |

# | API port | 11434 |

# 

# \## Simulation Engine

# 

# The simulator provides:

# 

# \- Academic grade estimation

# \- Academic performance classification

# \- Behavioral profile identification

# \- Simulation history

# \- Scenario comparison

# \- Sensitivity analysis through input perturbation

# 

# Simulation history is stored locally using SQLite.

# 

# \## Technology Stack

# 

# \- Python 3.11.18

# \- Flask

# \- HTML5, CSS3 and JavaScript

# \- Three.js

# \- Scikit-learn

# \- Pandas and NumPy

# \- SciPy

# \- Joblib

# \- SQLite

# \- Ollama

# \- Qwen2.5:3b

# 

# \## Installation

# 

# Run the following commands from the project root:

# 

# ```bash

# conda create -n gamegrade python=3.11

# conda activate gamegrade

# python -m pip install -r requirements.txt

# ```

# 

# Download the original dataset from Kaggle:

# 

# https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance

# 

# Place the CSV file inside the `data/` directory.

# 

# Run the Machine Learning notebook to generate any missing

# derived datasets, including `students\_clusters.csv`.

# 

# The trained models must be available in `models/`.

# 

# \## Ollama Setup

# 

# Install Ollama from https://ollama.com.

# 

# Download the language model:

# 

# ```bash

# ollama pull qwen2.5:3b

# ```

# 

# The default model can be changed using the

# `GAMEGRADE\_MODEL` environment variable.

# 

# \## Launch the Application

# 

# ```bash

# python dashboard/app.py

# ```

# 

# Open:

# 

# http://127.0.0.1:5000

# 

# \## Project Structure

# 

# ```text

# dashboard/

# ├── animations/

# │   └── scene.html

# ├── nexus/

# │   ├── \_\_init\_\_.py

# │   ├── core.py

# │   ├── legacy.py

# │   └── pages.json

# ├── static/

# │   ├── app.js

# │   ├── index.html

# │   └── style.css

# ├── app.py

# ├── engine.py

# ├── requirements.txt

# └── README.md

# ```

# 

# \## Additional Notes

# 

# \- Three.js requires Internet access and WebGL support.

# \- Voice narration depends on browser capabilities.

# \- Background music is optional and is not distributed

# &#x20; with this repository.

# \- Third-party academic PDF documents are excluded.

# \- RAG responses depend on the available knowledge base.

# \- Some experimental results require notebook-generated

# &#x20; CSV exports in the outputs/ directory.

# \- AI-generated responses may contain inaccuracies.

# \- Academic predictions are educational estimates.

# 

# \## Authors

# 

# \- \*\*Salima Fourati\*\*

# \- \*\*Rahma Saidi\*\*

# 

# Faculty of Sciences of Sfax — University of Sfax

# 

# Academic Year 2026–2027

# 

# \---

# 

# \*\*Game \& Grade — Gaming Meets Machine Learning\*\*

