const modeDescriptions = {
    "Professeur": "Apprenez les algorithmes, les formules mathématiques et les concepts ML à partir du cours et des TP.",
    "Data Scientist": "Analysez les données, les corrélations et les performances des modèles.",
    "Coach académique": "Interprétez votre profil et comparez différents scénarios académiques.",
    "Soutenance": "Entraînez-vous aux questions du jury et obtenez des corrections.",
    "Recherche": "Approfondissez les hypothèses, la méthodologie et les limites scientifiques du projet."
};

var nexusMode = "Professeur", chatMessages = [], chatBusy = false, chatInclude = false, chatError = "";
const main = document.querySelector('#main'), names = ['KNN', 'SVM', 'MLP', 'KMeans', 'CAH', 'Régression'],
    desc = ['Recherche des voisins les plus proches', 'Séparation optimale des classes', 'Réseau neuronal multicouche', 'Regroupement des étudiants', 'Classification hiérarchique', 'Prédiction des notes'];
let data = null;
const pages = [['accueil','Overview','M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z'],['donnees','Data Explorer','M3 3v18h18 M7 15l5-6 4 3 5-7'],['algorithmes','ML Lab','M12 3v18 M5 6l7 4 7-4 M5 18l7-4 7 4 M5 6v12 M19 6v12'],['simulation','Simulator','M4 6h16 M4 12h16 M4 18h16 M8 3v6 M16 9v6 M10 15v6'],['profils','Player Profiles','M8 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8 M2 21v-3a6 6 0 0 1 12 0v3 M16 4a4 4 0 0 1 0 8 M17 15a5 5 0 0 1 5 5'],['chatbot','Game Companion','M7 7h10l4 8a3 3 0 0 1-5 3l-2-2h-4l-2 2a3 3 0 0 1-5-3z M7 10v6 M4 13h6 M16 11h.1 M19 14h.1']];
const projectCards = [
['Comparer les étudiants','KNN compare les habitudes standardisées pour prédire Low, Medium ou High.','83,06 %','F1 macro CV4 · K = 12'],
['Séparer les niveaux','SVM distingue les trois niveaux académiques avec une frontière non linéaire.','87,50 %','F1 macro CV4 · RBF'],
['Prédire le niveau','MLP apprend les relations entre les habitudes et la réussite. Retenu selon la validation croisée.','87,66 %','F1 macro CV4 · 20 neurones, ReLU'],
['Identifier les profils','K-Means regroupe les habitudes sans utiliser la note. Deux profils : 3 966 et 3 795 étudiants.','0,2105','Silhouette · K = 2'],
['Comparer les regroupements','La CAH fusionne les profils similaires par la méthode de Ward. Comparée à K-Means sur deux groupes.','0,1866','Silhouette · 2 groupes'],
['Estimer la note','La régression linéaire estime la note sur 100 à partir des habitudes étudiantes.','90,97 %','R² test · MAE 5,20 points']
];
const fmt = x => Number(x).toLocaleString('fr-FR', {maximumFractionDigits: 2});
const esc = x => String(x).replace(/[&<>"']/g, c => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#39;'
}[c]));

function art(i) {
    let s = '';
    const colors = ['#e76f91', '#a995ff', '#f5ad76'];
    if (i === 2) {
        for (let l = 0; l < 3; l++) for (let j = 0; j < 4; j++) {
            let x = 30 + l * 70, y = 20 + j * 28;
            if (l < 2) for (let k = 0; k < 4; k++) s += `<path d="M${x} ${y} L${x + 70} ${20 + k * 28}" stroke="#a995ff" opacity=".35"/>`;
            s += `<circle cx="${x}" cy="${y}" r="6" fill="${colors[l]}"/>`
        }
    } else if (i === 4) {
        s = '<path d="M20 110 V85 H60 V110 M100 110 V85 H140 V110 M40 85 V55 H120 V85 M160 110 V65 H190 V110 M80 55 V20 H175 V65" stroke="#e76f91" stroke-width="3" fill="none"/>'
    } else if (i === 5) {
        for (let j = 0; j < 12; j++) s += `<path d="M20 ${30 + j * 7} Q100 ${145 - j * 3} 190 ${15 + j * 6}" fill="none" stroke="${colors[j % 3]}" opacity=".8"/>`
    } else {
        for (let j = 0; j < 60; j++) {
            let c = j % 3, x = 40 + c * 60 + Math.sin(j * 4.7) * 24, y = 65 + Math.cos(j * 2.7) * 35;
            s += `<circle cx="${x}" cy="${y}" r="${i === 3 ? 3.8 : 3}" fill="${colors[c]}"/>`;
            if (i === 0 && j % 5 === 0) s += `<path d="M100 65 L${x} ${y}" stroke="#ffd0a2" opacity=".6"/>`
        }
        if (i === 1) s += '<path d="M65 115 L115 10 L155 25 L105 125Z" fill="#a995ff" fill-opacity=".25" stroke="#e76f91"/>'
    }
    return `<svg viewBox="0 0 210 130" style="filter:drop-shadow(0 0 6px #b765d9)">${s}</svg>`
}

function tiles() {
    return `<div class="tiles">${names.map((n, i) => `<article class="tile">${art(i)}<h3>${n}</h3><p>${desc[i]}</p><button onclick="location.hash='algo/${i}'">Explorer →</button></article>`).join('')}</div>`
}

function home() {
    main.innerHTML = `<section class="hero"><div class="eyebrow">GAMING MEETS MACHINE LEARNING</div><h1>GAME &amp; GRADE</h1><p>Explorez · Analysez · Comprenez · Progressez</p></section><section class="wrap"><div class="stats">${[['Étudiants', data ? fmt(data.count) : '—'], ['Algorithmes', '6'], ['Note moyenne', data ? fmt(data.mean) + '/100' : '—'], ['Clusters', data?.clusters ?? '—']].map(([a, b]) => `<div class="stat"><span>${a}</span><strong>${b}</strong></div>`).join('')}</div><h2 class="sectiontitle">Choisissez votre expérience</h2>${tiles()}</section>`
}

function lab(i) {
    let n = names[i];
    if (!n) return;
    main.innerHTML = `<section class="wrap"><div class="eyebrow">EXPÉRIENCE 0${i + 1} / ML LAB</div><h2>${n} — ${desc[i]}</h2><div class="controls">${[0, 3].includes(i) ? '<label>Nombre K<input id="k" type="number" min="2" max="15" value="' + (i===0?12:2) + '"></label>' : ''}${i === 1 ? '<label>Noyau<select id="kernel"><option>rbf</option><option>linear</option><option>poly</option></select></label><label>C<input id="C" type="number" min="0.01" step="0.1" value="1"></label><label>Gamma<input id="gamma" type="number" min="0.001" step="0.01" value="0.1"></label>' : ''}<button id="launch">Lancer l’expérience</button></div><div class="project-result panel"><div><small>GAME & GRADE / APPLICATION</small><h3>${projectCards[i][0]}</h3><p>${projectCards[i][1]}</p></div><div><strong>${projectCards[i][2]}</strong><small>${projectCards[i][3]}</small></div></div><iframe id="scene" title="Animation scientifique 3D" allowfullscreen></iframe><p>Expérience sur un échantillon du dataset. Les projections PCA et les modèles expérimentaux sont distincts des modèles sauvegardés. La régression animée utilise une descente de gradient sur une variable.</p></section>`;
    let launch = () => {
        const music=document.querySelector("#music"); if(music) music.volume=.25;
        let q = new URLSearchParams();
        for (let id of ['k', 'C', 'gamma', 'kernel']) {
            let e = document.getElementById(id);
            if (e) q.set(id, e.value)
        }
        document.querySelector('#scene').src = '/scene/' + encodeURIComponent(n) + '?' + q
    };
    document.querySelector('#launch').onclick = launch;
    launch()
}

function table(rows) {
    if (!rows.length) return '<p>Aucune donnée disponible.</p>';
    let keys = Object.keys(rows[0]);
    return `<div class="scroll"><table><thead><tr>${keys.map(k => `<th>${esc(k)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${keys.map(k => `<td>${esc(typeof r[k] === 'number' ? fmt(r[k]) : r[k])}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`
}

const labels = {
    age: 'Âge',
    gender: 'Genre',
    gaming_hours: 'Heures de jeu',
    study_hours: 'Heures d’étude',
    sleep_hours: 'Heures de sommeil',
    attendance: 'Assiduité (%)',
    gaming_genre: 'Genre de jeu',
    social_activity: 'Activité sociale',
    device_usage: 'Utilisation des appareils',
    reaction_time_ms: 'Temps de réaction (ms)',
    addiction_score: 'Score d’addiction',
    stress_level: 'Niveau de stress'
};

function render() {
    let h = location.hash.slice(1) || 'accueil';
    document.querySelector('#nav').innerHTML = pages.map(([k,v,path]) => {const active=h===k||(k==='algorithmes'&&h.startsWith('algo/'));return `<a class="${active?'active':''}" ${active?'aria-current="page"':''} href="#${k}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${path}"/></svg><span>${v}</span></a>`}).join('');
    if (h === 'accueil') return home();
    if (h.startsWith('algo/')) return lab(Number(h.split('/')[1]));
    if (h === 'algorithmes') {
        main.innerHTML = `<section class="wrap"><h2>ML Lab — Nos modèles en action</h2>${tiles()}</section>`;
        return
    }
    if (h === 'chatbot') {
        chatView();
        return
    }
    if (!data) {
        main.innerHTML = '<section class="wrap error">Dataset indisponible. Vérifiez le dossier data.</section>';
        return
    }
    if (h === 'donnees') {
        explorer();
        return
    }
    if (h === 'profils') {
        main.innerHTML = `<section class="wrap"><h2>Profils étudiants</h2><div class="panel">${table(data.profiles)}${data.profiles.length ? '' : '<p>Exportez students_clusters.csv depuis le notebook.</p>'}</div><div class="panel"><div class="charthead"><div><small>BASE DE DONNÉES / SQLITE</small><h2>Historique des simulations</h2></div><button id="refresh-history">Actualiser</button></div><p id="history-count"></p><div id="history">Chargement…</div></div></section>`;
        document.querySelector('#refresh-history').onclick = loadHistory;
        loadHistory();
        return
    }
    if (h === 'simulation') {
        main.innerHTML = `<section class="wrap"><h2>Simulateur de performance</h2><form id="form" class="panel"><div class="formgrid">${Object.entries(data.schema).map(([k, v]) => `<label>${esc(labels[k] || k)}${v.options ? `<select name="${k}">${v.options.map(o => `<option>${esc(o)}</option>`).join('')}</select>` : `<input name="${k}" type="number" min="${v.min}" max="${v.max}" step="any" value="${v.value}">`}</label>`).join('')}</div><p><button>Calculer les prédictions</button></p><div id="result"></div><small>Estimations statistiques, non causales.</small></form></section>`;
        document.querySelector('#form').onsubmit = async e => {
            e.preventDefault();
            let row = Object.fromEntries(new FormData(e.target));
            for (let k in row) if (!data.schema[k].options) row[k] = Number(row[k]);
            let r = document.querySelector('#result');
            r.textContent = 'Calcul…';
            try {
                let res = await fetch('/api/predict', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(row)
                });
                let j = await res.json();
                if (!res.ok) throw Error(j.error || 'Simulation impossible');
                r.innerHTML = Object.entries(j).map(([k, v]) => `<p>${esc(k)} : <strong>${esc(v)}</strong></p>`).join('') + '<p>✓ Simulation enregistrée. <a href="#profils">Voir l’historique</a></p>'
            } catch (e) {
                r.textContent = e.message
            }
        }
    }
}

window.addEventListener('hashchange', render);
render();
fetch('/api/data').then(r => {
    if (!r.ok) throw Error('Dataset indisponible');
    return r.json()
}).then(d => {
    data = d;
    render()
}).catch(e => console.error(e));

function explorer() {
    const a = data.analytics;
    main.innerHTML = `<section class="wrap explorer"><div class="eyebrow">OBSERVATOIRE / DONNÉES NETTOYÉES</div><h2>Comprendre les habitudes étudiantes</h2><div class="metrics">${[['Étudiants', fmt(data.count)], ['Note moyenne', fmt(data.mean) + ' / 100'], ['Jeu', fmt(data.gaming) + ' h'], ['Études', fmt(a.study) + ' h'], ['Sommeil', fmt(a.sleep) + ' h']].map(([k, v]) => `<div class="stat"><span>${k}</span><strong>${v}</strong></div>`).join('')}</div><div class="analytics"><article class="panel wide"><div class="charthead"><div><small>01 / RELATIONS</small><h3>Habitudes et réussite</h3></div><select id="axis"><option value="gaming_hours">Temps de jeu</option><option value="study_hours">Temps d’étude</option></select></div><div id="scatter"></div><p id="interpret"></p></article><article class="panel"><small>02 / DISTRIBUTION</small><h3>Répartition des notes</h3><svg viewBox="0 0 360 220" class="mini">${a.histogram.map((v, i) => `<rect class="rise" x="${30 + i * 32}" y="${180 - v / Math.max(...a.histogram) * 145}" width="24" height="${v / Math.max(...a.histogram) * 145}" rx="4" fill="${['#7665b5', '#e76f91', '#f5ad76'][Math.floor(i / 4)]}"><title>${i * 10}–${i * 10 + 10} : ${v}</title></rect><text x="${42 + i * 32}" y="200" text-anchor="middle">${i * 10}</text>`).join('')}<path d="M25 180 H350" stroke="#bba4d5"/><text x="180" y="217" text-anchor="middle">Note / 100</text></svg><h3>Niveaux académiques</h3><div class="stack">${a.levels.map((v, i) => `<div style="width:${v / data.count * 100}%;background:${['#e76f91', '#f5ad76', '#9984ef'][i]}" title="${v}"></div>`).join('')}</div>${a.levels.map((v, i) => `<div class="legendline"><span>${['Faible', 'Moyen', 'Élevé'][i]}</span><b>${fmt(v / data.count * 100)} %</b></div>`).join('')}</article><article class="panel full"><small>03 / CORRÉLATIONS DE PEARSON</small><h3>Variables associées aux notes</h3><div class="corrgrid">${Object.entries(a.correlations).sort((x, y) => Math.abs(y[1]) - Math.abs(x[1])).map(([k, v]) => `<div class="corrrow"><span>${labels[k] || k}</span><div class="corrtrack"><i style="left:${v < 0 ? 50 + v * 50 : 50}%;width:${Math.abs(v) * 50}%;background:${v < 0 ? '#e76f91' : '#a995ff'}"></i></div><b>${v.toFixed(2)}</b></div>`).join('')}</div><p>Une corrélation ne démontre pas une relation causale.</p></article></div></section>`;

    function scatter() {
        let k = document.querySelector('#axis').value, xmax = k === 'gaming_hours' ? 8 : 10, pts = data.points,
            r = a.correlations[k];
        let mx = pts.reduce((s, p) => s + p[k], 0) / pts.length,
            my = pts.reduce((s, p) => s + p.grades, 0) / pts.length,
            b = pts.reduce((s, p) => s + (p[k] - mx) * (p.grades - my), 0) / pts.reduce((s, p) => s + (p[k] - mx) ** 2, 0);
        let y = x => 220 - (my + b * (x - mx)) * 1.9;
        document.querySelector('#scatter').innerHTML = `<svg class="mini" viewBox="0 0 600 265"><defs><clipPath id="plotclip"><rect x="48" y="30" width="530" height="190"/></clipPath></defs>${Array.from({length: 6}, (_, i) => `<path d="M48 ${220 - i * 38} H578" stroke="#ffffff18"/><text x="40" y="${224 - i * 38}" text-anchor="end">${i * 20}</text>`).join('')}${Array.from({length: 6}, (_, i) => `<text x="${48 + i * 106}" y="240" text-anchor="middle">${fmt(i * xmax / 5)}</text>`).join('')}<g clip-path="url(#plotclip)">${pts.map((p, i) => `<circle class="dot" style="animation-delay:${i % 30 * 12}ms" cx="${48 + p[k] / xmax * 530}" cy="${220 - p.grades * 1.9}" r="3" fill="${p.grades < 50 ? '#e76f91' : p.grades < 75 ? '#f5ad76' : '#a995ff'}"><title>${fmt(p[k])} h · ${fmt(p.grades)}/100</title></circle>`).join('')}<path d="M48 ${y(0)} L578 ${y(xmax)}" stroke="#ffd0a2" stroke-width="2.5"/></g><text x="48" y="16">Note / 100</text><text x="313" y="260" text-anchor="middle">${labels[k]} (h)</text></svg>`;
        document.querySelector('#interpret').textContent = `Corrélation sur les données nettoyées : ${r.toFixed(2)}. Nuage et droite calculés sur ${pts.length} observations. Survolez un point pour consulter ses valeurs.`
    }

    document.querySelector('#axis').onchange = scatter;
    scatter()
}

async function loadHistory() {
    const el = document.querySelector('#history'), count = document.querySelector('#history-count');
    if (!el) return;
    try {
        const res = await fetch('/api/simulations');
        if (!res.ok) throw Error('Historique indisponible');
        const rows = await res.json();
        count.textContent = rows.length + ' simulation(s) enregistrée(s)';
        const keys = Object.keys(labels);
        el.innerHTML = rows.length ? `<div class="history-scroll"><table><thead><tr>${['ID', 'Date', ...keys.map(k => labels[k]), 'Note estimée', 'Niveau académique', 'Cluster'].map(k => `<th>${esc(k)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${[r.id, new Date(r.created_at).toLocaleString('fr-FR'), ...keys.map(k => r.inputs[k] ?? '—'), r.results['Note estimée'], r.results['Niveau académique'], r.results['Profil']].map(v => `<td>${esc(v)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>` : '<p>Aucune simulation enregistrée. <a href="#simulation">Lancer une simulation</a></p>'
    } catch (e) {
        el.textContent = e.message
    }
}

function chatView() {
    main.innerHTML = `<section class="wrap"><div class="eyebrow">GAME & GRADE / INTELLIGENCE ARTIFICIELLE LOCALE</div><h2>Game Companion — Play smart. Study smarter.</h2><div class="panel chatpanel"><div class="chathead"><strong>✦ GAME COMPANION</strong><small>Ollama · IA locale</small><button id="chatreset">Nouvelle discussion</button></div><div class="chatprompts"><select id="nexusmode">${["Professeur", "Data Scientist", "Coach académique", "Soutenance", "Recherche"].map(m => `<option ${m === nexusMode ? "selected" : ""}>${m}</option>`).join("")}</select></div><div id="mode-description" class="mode-description" aria-live="polite">${esc(modeDescriptions[nexusMode])}</div><div id="chatlog" aria-live="polite"></div><div class="chatprompts">${['Comment KNN prédit-il nos niveaux académiques ?', 'Interprète les corrélations du dataset', 'Compare K-Means et CAH', 'Explique ma dernière simulation'].map((q, i) => `<button data-q="${esc(q)}" data-sim="${i === 3}">${esc(q)}</button>`).join('')}</div><label><input type="checkbox" id="chatinclude" ${chatInclude ? 'checked' : ''}> Inclure ma dernière simulation dans le contexte</label><form id="chatform"><textarea id="chatinput" maxlength="4000" required placeholder="Posez votre question sur le Machine Learning…"></textarea><button id="chatsend">Envoyer</button></form><small>Les réponses peuvent contenir des erreurs. Vérifiez les résultats dans le notebook.</small></div></section>`;
    document.querySelector('#nexusmode').onchange = e => {
        nexusMode = e.target.value;
        document.querySelector('#mode-description').textContent = modeDescriptions[nexusMode];
    };
    document.querySelector('#chatinclude').onchange = e => chatInclude = e.target.checked;
    document.querySelector('#chatreset').onclick = () => {
        if (!chatBusy) {
            chatMessages = [];
            chatError = '';
            chatView()
        }
    };
    document.querySelectorAll('[data-q]').forEach(b => b.onclick = () => {
        if (b.dataset.sim === 'true') {
            chatInclude = true;
            document.querySelector('#chatinclude').checked = true
        }
        sendChat(b.dataset.q)
    });
    document.querySelector('#chatform').onsubmit = e => {
        e.preventDefault();
        let t = document.querySelector('#chatinput');
        let q = t.value.trim();
        if (q && !chatBusy) {
            t.value = '';
            sendChat(q)
        }
    };
    paintChat()
}

function paintChat() {
    let log = document.querySelector('#chatlog');
    if (!log) return;
    log.innerHTML = chatMessages.length ? chatMessages.map(m => `<div class="chatbubble ${m.role}"><small>${m.role === 'user' ? 'VOUS' : 'GAME COMPANION'}</small><div>${esc(m.content)}</div></div>`).join('') : '<div class="chatbubble assistant">Bonjour ! Explorez les algorithmes, les statistiques et vos simulations avec moi.</div>';
    if (chatBusy) log.insertAdjacentHTML('beforeend', '<p>Analyse en cours…</p>');
    if (chatError) log.insertAdjacentHTML('beforeend', `<p class="error">${esc(chatError)}</p>`);
    document.querySelector('#chatsend').disabled = chatBusy;
    log.scrollTop = log.scrollHeight
}

async function sendChat(q) {
    if (chatBusy) return;
    chatMessages.push({role: 'user', content: q});
    chatBusy = true;
    chatError = '';
    paintChat();
    try {
        let r = await fetch('/api/chat', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({messages: chatMessages.slice(-19), include_simulation: chatInclude, mode: nexusMode})
        });
        let j = await r.json();
        if (!r.ok) throw Error(j.error);
        chatMessages.push({role: 'assistant', content: j.answer})
    } catch (e) {
        chatError = e.message
    } finally {
        chatBusy = false;
        paintChat()
    }
}

