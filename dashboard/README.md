# Game & Grade — Dashboard V2
Remplacer l'ancien dossier dashboard (garder une copie). Depuis la racine du projet :

```
conda activate gamegrade
python -m pip install -r dashboard/requirements.txt
python dashboard/app.py
```
Ouvrir http://127.0.0.1:8501. Arrêter avec Ctrl+C.
Le CSV doit être dans data/ et les modèles joblib de confiance dans models/. Les profils nécessitent students_clusters.csv. Three.js est chargé depuis un CDN : Internet et WebGL nécessaires. Les six scènes utilisent des expériences distinctes des modèles finaux. Le chatbot est une page réservée. Le frontend est HTML/CSS/JS natif avec Flask, sans compilation Node. Les illustrations sont des SVG originaux. Les statistiques sont calculées depuis les données, sans scores fictifs.

Version 3 : lancement sur http://127.0.0.1:5000. Dans une scène, cliquez sur Écouter l’explication pour la narration française par étapes. La voix dépend du navigateur et des voix installées. Rejouer relance l’animation sans voix. Three.js nécessite Internet.

V5 : exemples pédagogiques référencés au cours et TP3/4/5. Intro.wav est une composition synthétique originale, non officielle. Pour un fichier audio autorisé, remplacer intro.wav ou modifier le chemin dans index.html. Le son est déclenché par clic et arrêté lors de la navigation.

## V6
Ajouter le fichier audio autorisé `static/granforma-overmono.mp3` (non fourni). Sans ce fichier, le dashboard fonctionne sans musique. Les simulations réussies sont enregistrées dans `../data/simulations.sqlite3` ; conserver ce fichier pour garder l’historique. Les trois modèles sont requis.

## V8 NEXUS
`ollama pull qwen3:8b` puis `python dashboard/app.py`. Alternative PowerShell : `$env:GAMEGRADE_MODEL="qwen2.5:7b"`. RAG lexical TF-IDF sur pages PDF pré-extraites, cinq modes, dictée et lecture selon navigateur. Cochez le contexte simulation pour comparer les cinq dernières et tester « si je joue 2 heures de moins ». Sensibilité par perturbation, pas SHAP. Exportez les tableaux du notebook dans outputs/resultats_finaux.csv, resultats_regression.csv, resultats_clustering.csv, resultats_optimises.csv. Les fichiers manquants ne sont pas inventés. Conservez votre MP3 et data/simulations.sqlite3.

## V9 — Game Companion / ML Lab
Remplacer uniquement le dossier dashboard après sauvegarde. Conserver data/, models/, outputs/ et le fichier dashboard/static/granforma-overmono.mp3 de votre installation : le MP3 n'est pas présent dans l'archive source V8. Copier ce fichier dans le nouveau dossier static. Le lecteur conserve la musique entre les pages et réduit son volume pendant la narration. Les résultats affichés dans ML Lab proviennent du notebook fourni, distincts des expériences 3D sur échantillon. Le chatbot utilise par défaut qwen2.5:3b (GAMEGRADE_MODEL permet de changer le modèle). Les documents RAG sont conservés.

Lancement : `conda activate gamegrade`, puis `python dashboard/app.py` depuis la racine du projet. Ouvrir http://127.0.0.1:5000. Installer le modèle local si nécessaire : `ollama pull qwen2.5:3b`.
