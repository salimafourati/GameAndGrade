from pathlib import Path
import sys,json,sqlite3
from datetime import datetime, timezone
import pandas as pd
import numpy as np
import joblib
from flask import Flask, jsonify, request, send_from_directory
from engine import experiment, features
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
sys.path.insert(0,str(ROOT))
app=Flask(__name__,static_folder="static")
def data():
    for name in ["students_clusters.csv","Gaming_Academic_Performance_updated.csv","Gaming_Academic_Performance_updated(1).csv"]:
        path=ROOT/"data"/name
        if path.exists():
            d=pd.read_csv(path)
            return d[d.grades.between(0,100)&(d.addiction_score>=0)].copy()
    raise FileNotFoundError("Placez le CSV dans le dossier data du projet.")
@app.errorhandler(Exception)
def error(e):
    return jsonify(error=str(e)),500
@app.get("/")
def home(): return send_from_directory(HERE/"static","index.html")
@app.get("/api/data")
def overview():
    d=data()
    fields=[c for c in d.columns if c not in ["student_id","grades","cluster_kmeans","cluster_cah","performance_level"]]
    schema={}
    for c in fields:
        s=d[c]
        schema[c]=dict(min=float(s.min()),max=float(s.max()),value=float(s.median())) if pd.api.types.is_numeric_dtype(s) else dict(options=sorted(s.astype(str).unique().tolist()))
    profiles=d.groupby("cluster_kmeans")[features+["grades"]].mean().round(2).reset_index().to_dict("records") if "cluster_kmeans" in d else []
    analytics={"correlations":{c:float(d[c].corr(d.grades)) for c in features+['device_usage','reaction_time_ms','age']},"histogram":np.histogram(d.grades,bins=np.arange(0,101,10))[0].tolist(),"levels":[int((d.grades<50).sum()),int(((d.grades>=50)&(d.grades<75)).sum()),int((d.grades>=75).sum())],"study":float(d.study_hours.mean()),"sleep":float(d.sleep_hours.mean()),"attendance":float(d.attendance.mean())}
    return jsonify(analytics=analytics,count=len(d),mean=float(d.grades.mean()),gaming=float(d.gaming_hours.mean()),clusters=len(profiles) if profiles else None,profiles=profiles,schema=schema,points=d.sample(min(400,len(d)),random_state=42)[["gaming_hours","study_hours","grades"]].to_dict("records"))
@app.get("/scene/<algo>")
def scene(algo):
    if algo not in ["KNN","SVM","MLP","KMeans","CAH","Régression"]: return "Algorithme inconnu",404
    k=max(2,min(15,int(request.args.get("k",3))))
    C=max(.01,min(100,float(request.args.get("C",1))))
    gamma=max(.001,min(10,float(request.args.get("gamma",.1))))
    kernel=request.args.get("kernel","rbf")
    if kernel not in ["rbf","linear","poly"]: kernel="rbf"
    payload=experiment(data(),algo,k,C,gamma,kernel,42)
    return (HERE/"animations/scene.html").read_text(encoding="utf-8").replace("__PAYLOAD__",json.dumps(payload))
DB=ROOT/"data"/"simulations.sqlite3"
def db():
    DB.parent.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(DB)
    con.row_factory=sqlite3.Row
    con.execute("CREATE TABLE IF NOT EXISTS simulations (id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT NOT NULL, inputs TEXT NOT NULL, results TEXT NOT NULL)")
    return con
@app.get("/api/simulations")
def simulations():
    from contextlib import closing
    with closing(db()) as con:
        rows=con.execute("SELECT * FROM simulations ORDER BY id DESC").fetchall()
    return jsonify([dict(id=r['id'],created_at=r['created_at'],inputs=json.loads(r['inputs']),results=json.loads(r['results'])) for r in rows])
@app.post("/api/predict")
def predict():
    row=pd.DataFrame([request.get_json()])
    out={}
    for file,label in [("meilleur_classificateur.joblib","Niveau académique"),("regression_lineaire.joblib","Note estimée"),("clustering_kmeans.joblib","Profil")]:
        path=ROOT/"models"/file
        if not path.exists(): out[label]="Modèle absent";continue
        m=joblib.load(path)
        v=m["pipeline"].predict(row[m["variables"]])[0]
        out[label]=round(float(v),2) if isinstance(v,(float,np.floating)) else str(v)
    if any(v=="Modèle absent" for v in out.values()):
        return jsonify(error="Les trois modèles doivent être disponibles pour enregistrer une simulation."),400
    from contextlib import closing
    with closing(db()) as con:
        with con:
            con.execute("INSERT INTO simulations(created_at,inputs,results) VALUES (?,?,?)",(datetime.now(timezone.utc).isoformat(),json.dumps(request.get_json(),ensure_ascii=False),json.dumps(out,ensure_ascii=False)))
    return jsonify(out)
@app.post("/api/chat")
def chat():
    from nexus.core import answer
    from contextlib import closing
    body=request.get_json(silent=True) or {}
    messages=body.get("messages",[])
    if not isinstance(messages,list) or not messages or len(messages)>20 or any(not isinstance(m,dict) or m.get("role") not in ("user","assistant") or not isinstance(m.get("content"),str) or len(m["content"])>4000 for m in messages) or messages[-1]["role"]!="user":
        return jsonify(error="Conversation invalide."),400
    context={}
    try:
        overview_data=overview().get_json()
        context={k:v for k,v in overview_data.items() if k not in ("points","schema")}
    except Exception:
        context["donnees"]="Dataset indisponible"
    if body.get("include_simulation") is True:
        with closing(db()) as con:
            r=con.execute("SELECT inputs,results FROM simulations ORDER BY id DESC LIMIT 1").fetchone()
            context["historique"]=[dict(id=x[0],inputs=json.loads(x[1]),results=json.loads(x[2])) for x in con.execute("SELECT id,inputs,results FROM simulations ORDER BY id DESC LIMIT 5")]
            context["derniere_simulation"]={"inputs":json.loads(r[0]),"results":json.loads(r[1])} if r else None
    try:
        return jsonify(answer=answer(messages,context,body.get("mode","Professeur")))
    except Exception:
        return jsonify(error="Ollama indisponible ou modèle absent. Lancez Ollama et vérifiez qwen2.5:3b."),503
if __name__=="__main__": app.run(port=5000,debug=False)
