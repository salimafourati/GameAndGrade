import json, os, urllib.request, urllib.error

def answer(messages, context):
    system = '''Tu es Game & Grade AI, assistant pédagogique francophone de machine learning. Explique KNN, SVM, MLP, KMeans, CAH, régression, prétraitement, validation croisée et métriques avec des exemples détaillés. Utilise uniquement les statistiques fournies pour les résultats du projet. Ne prétends pas connaître les scores de test absents. Les corrélations ne prouvent pas la causalité. Les prédictions ne sont pas des diagnostics. Les simulations sont des estimations, pas des observations réelles. Tu es un chatbot sans outils ni actions. Si une information manque, dis-le. Réponds en français clair, avec formules en texte simple. Contexte calculé localement : ''' + json.dumps(context, ensure_ascii=False)
    payload = {'model':os.getenv('GAMEGRADE_MODEL','qwen2.5:7b'),'stream':False,'messages':[{'role':'system','content':system}]+messages,'options':{'temperature':0.2}}
    req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=180) as response:
        return json.load(response)['message']['content']
