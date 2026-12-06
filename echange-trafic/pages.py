STYLE = """*{box-sizing:border-box}body{font-family:Arial,sans-serif;max-width:1060px;margin:20px auto;padding:0 14px;background:#090d1e;color:#fff}
h1{margin:0 0 10px;font-size:28px}.sub{color:#cbd5e1;margin:0 auto 18px;font-size:14px;max-width:740px}
.top{display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;background:#121936;border:1px solid #6d28d9;padding:10px 14px;border-radius:12px;margin-bottom:18px}
.top a{color:#93c5fd;text-decoration:none;font-weight:bold;margin-right:12px}
.hero{background:linear-gradient(135deg,#172554,#312e81 50%,#4c1d95);border:1.5px solid #8b5cf6;border-radius:18px;padding:34px 20px;text-align:center;margin-bottom:22px}
.hero-banner{width:100%;max-width:680px;height:130px;margin:0 auto 14px;display:block;border-radius:12px}
.cta{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:16px}
.btn,.btn2,.pill{border:none;border-radius:999px;padding:11px 22px;font-weight:bold;cursor:pointer;text-decoration:none;display:inline-block;color:#fff;font-size:14px}
.btn{background:#7c3aed;border:1px solid #ddd6fe}.btn2{background:#0f172a;border:1px solid #93c5fd}.pill{background:#5b21b6;border:1px solid #a78bfa;padding:7px 15px}
.box{background:#121936;border:1px solid #6d28d9;padding:18px;border-radius:14px;margin-bottom:18px;max-width:520px}.panel{display:none;margin:0 auto 22px}
label{display:block;margin-top:10px;font-size:13px;font-weight:bold}input,textarea{width:100%;padding:9px 11px;margin-top:4px;border:1px solid #334155;border-radius:8px;background:#090d1e;color:#fff}
.wallet{background:#1e293b;border:1px solid #818cf8;padding:12px 16px;border-radius:10px;margin-bottom:16px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}.wallet strong{color:#38bdf8}
.err{background:#450a0a;border:1px solid #f87171;color:#fecaca;padding:10px;border-radius:8px;margin-bottom:12px}
.ok{background:#052e16;border:1px solid #4ade80;color:#bbf7d0;padding:10px;border-radius:8px;margin-bottom:12px}
.banner{display:none;padding:12px;border-radius:8px;margin-bottom:14px;font-weight:bold}
.wait{background:#422006;border:1px solid #facc15;color:#fef08a}.fail{background:#450a0a;border:1px solid #f87171;color:#fecaca}.cap{background:#172554;border:1px solid #60a5fa}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(275px,1fr));gap:16px}
.card{position:relative;background:linear-gradient(145deg,#1d4ed8,#3730a3 55%,#4c1d95);border:1.5px solid #8b5cf6;border-radius:14px;padding:30px 16px 16px;text-align:center;display:flex;flex-direction:column;justify-content:space-between;min-height:200px}
.card.vip{border-color:#fbbf24}.tag{position:absolute;top:0;left:50%;transform:translateX(-50%);background:#4c1d95;border:1px solid #a78bfa;border-top:none;font-size:11px;font-weight:bold;padding:3px 12px;border-bottom-left-radius:10px;border-bottom-right-radius:10px}
.card.vip .tag{background:#78350f;border-color:#fbbf24}.foot{display:flex;justify-content:space-between;align-items:center;gap:8px;text-align:left;border-top:1px solid rgba(255,255,255,.15);padding-top:10px;font-size:12px;font-weight:bold}
.vis-card{background:linear-gradient(160deg,#121936,#1e1b4b);border:1px solid #6d28d9;border-radius:14px;padding:16px;text-align:center}.vis-card svg{width:100%;height:115px;border-radius:10px;margin-bottom:10px;display:block}"""

HOME = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Accueil</title><style>{{s}}</style></head><body>
<div class="top"><div><a href="/">Accueil</a>{% if u %}<a href="/liens">Liens</a><a href="/tarif">Tarif</a><a href="/ajouter-lien">Ajouter votre lien</a>{% endif %}</div><div>1000 points = 100 vues</div></div>
{% if err %}<div class="err">{{err}}</div>{% endif %}{% if msg %}<div class="ok">{{msg}}</div>{% endif %}
<div class="hero">
<svg class="hero-banner" viewBox="0 0 680 130" xmlns="http://www.w3.org/2000/svg"><rect width="680" height="130" rx="12" fill="#0f172a" stroke="#a78bfa" stroke-width="1.5"/><circle cx="150" cy="65" r="26" fill="#1d4ed8" stroke="#93c5fd" stroke-width="2"/><text x="150" y="70" text-anchor="middle" fill="#fff" font-size="13" font-weight="bold">URL</text><line x1="176" y1="65" x2="314" y2="65" stroke="#38bdf8" stroke-width="3" stroke-dasharray="6 4"/><circle cx="340" cy="65" r="26" fill="#5b21b6" stroke="#ddd6fe" stroke-width="2"/><text x="340" y="70" text-anchor="middle" fill="#fff" font-size="13" font-weight="bold">10s</text><line x1="366" y1="65" x2="504" y2="65" stroke="#fbbf24" stroke-width="3" stroke-dasharray="6 4"/><circle cx="530" cy="65" r="26" fill="#78350f" stroke="#fbbf24" stroke-width="2"/><text x="530" y="70" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="bold">TOP</text></svg>
<h1>Échange de Liens — Diffusez vos URLs et gagnez des points</h1>
<p class="sub">Plateforme d'échange de visites entre membres : 1000 points offerts à l'inscription et visites chronométrées de 10 secondes.</p>
<div class="cta">{% if u %}<a class="btn" href="/liens">Voir les liens</a>{% else %}<button class="btn" onclick="openP('r')">S'inscrire</button><button class="btn2" onclick="openP('l')">Se connecter</button>{% endif %}</div></div>
<div id="r" class="box panel"><h3>S'inscrire (+1000 points)</h3><form method="POST" action="/register"><label>E-mail</label><input type="email" name="email" required><label>Mot de passe</label><input type="password" name="password" required><button class="btn" style="margin-top:12px">S'inscrire</button></form></div>
<div id="l" class="box panel"><h3>Se connecter</h3><form method="POST" action="/login"><label>E-mail</label><input type="email" name="email" required><label>Mot de passe</label><input type="password" name="password" required><button class="btn" style="margin-top:12px">Se connecter</button></form></div>
<div class="grid">
<div class="vis-card"><svg viewBox="0 0 320 115" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="115" fill="#172554"/><rect x="35" y="24" width="110" height="66" rx="10" fill="#1e3a8a" stroke="#60a5fa" stroke-width="2"/><text x="90" y="54" text-anchor="middle" fill="#93c5fd" font-size="12" font-weight="bold">INSCRIPTION</text><text x="90" y="74" text-anchor="middle" fill="#38bdf8" font-size="14" font-weight="bold">1000 PTS</text><path d="M155 57 L175 57" stroke="#38bdf8" stroke-width="3"/><rect x="185" y="24" width="100" height="66" rx="10" fill="#312e81" stroke="#a78bfa" stroke-width="2"/><text x="235" y="54" text-anchor="middle" fill="#e9d5ff" font-size="12" font-weight="bold">TRAFIC</text><text x="235" y="74" text-anchor="middle" fill="#fff" font-size="14" font-weight="bold">100 VUES</text></svg><b>Démarrez avec 1000 points</b><p class="sub" style="margin:4px 0 0;font-size:12px">Équivalent à 100 vues dès la création de votre compte.</p></div>
<div class="vis-card"><svg viewBox="0 0 320 115" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="115" fill="#1e1b4b"/><circle cx="105" cy="58" r="30" fill="#4c1d95" stroke="#c4b5fd" stroke-width="2"/><text x="105" y="63" text-anchor="middle" fill="#fff" font-size="14" font-weight="bold">10 SEC</text><rect x="155" y="34" width="130" height="48" rx="10" fill="#172554" stroke="#38bdf8" stroke-width="2"/><text x="220" y="55" text-anchor="middle" fill="#bae6fd" font-size="11" font-weight="bold">CAPTCHA +10</text><text x="220" y="71" text-anchor="middle" fill="#38bdf8" font-size="11">RÉCOMPENSE</text></svg><b>Visite vérifiée 10s</b><p class="sub" style="margin:4px 0 0;font-size:12px">Restez 10 secondes sur le lien ouvert et validez le CAPTCHA.</p></div>
<div class="vis-card"><svg viewBox="0 0 320 115" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="115" fill="#2e1065"/><rect x="40" y="20" width="240" height="24" rx="6" fill="#78350f" stroke="#fbbf24" stroke-width="1.5"/><text x="160" y="36" text-anchor="middle" fill="#fef3c7" font-size="11" font-weight="bold">★ LIENS PRIORITAIRES & À VIE</text><rect x="55" y="52" width="210" height="18" rx="5" fill="#1e3a8a" opacity="0.8"/><rect x="70" y="76" width="180" height="16" rx="5" fill="#1e293b" opacity="0.7"/></svg><b>En tête de liste & à vie</b><p class="sub" style="margin:4px 0 0;font-size:12px">Les packs passent en priorité et l'offre 50€ garde vos liens à vie.</p></div>
</div>
<script>function openP(id){document.getElementById('r').style.display=id==='r'?'block':'none';document.getElementById('l').style.display=id==='l'?'block':'none';}</script>
</body></html>"""

LINKS = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Liens</title><style>{{s}}</style></head><body>
<div class="top"><div><a href="/">Accueil</a><a href="/liens">Liens</a><a href="/tarif">Tarif</a></div><div>{{u['email']}} • <a href="/logout" style="color:#fca5a5;margin:0">Déconnexion</a></div></div>
<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;margin-bottom:12px"><h1 style="margin:0">Liens</h1><div style="display:flex;gap:8px"><a class="btn2" href="/tarif">Tarif</a><a class="btn" href="/ajouter-lien">Ajouter votre lien</a></div></div>
<div class="wallet"><div>{% if u['lifetime_links'] %}Statut : <strong>À VIE</strong>{% else %}Solde : <strong>{{u['points']}} points</strong> = <strong>{{u['points']//10}} vue(s)</strong>{% endif %}</div><div>1000 points = 100 vues</div></div>
{% if err %}<div class="err">{{err}}</div>{% endif %}{% if msg %}<div class="ok">{{msg}}</div>{% endif %}
<div id="tB" class="banner wait">⏱️ Restez sur <span id="tS"></span> pendant <span id="tC">10</span>s...</div><div id="fB" class="banner fail"></div>
<div id="cB" class="banner cap"><form method="POST" action="/verify-captcha"><label id="cQ">Combien font {{a}} + {{b}} ?</label><input type="number" name="ans" required><button class="btn" style="margin-top:10px">Valider (+10 points)</button></form></div>
<div class="grid">{% for l in links %}<div class="card {% if l['is_priority'] or l['is_lifetime'] %}vip{% endif %}"><div class="tag">{% if l['is_lifetime'] %}⭐ VIP À VIE{% elif l['is_priority'] %}⭐ PRIORITAIRE{% else %}{{l['views_left']}} vue(s){% endif %}</div>
<div><h3 style="margin:6px 0">{{l['site_name']}}</h3><p class="sub" style="font-size:12px;margin:0 0 14px">{{l['description'] or 'Visite 10s'}}</p></div>
<div class="foot"><div>⏳ Duration: 10 sec<br>🪙 Reward: 10<br><span style="color:#cbd5e1;font-weight:normal">{% if l['is_lifetime'] %}Visible à vie{% else %}Vues : {{l['views_left']}}{% endif %}</span></div>
<a class="pill" href="{{l['url']}}" target="_blank" rel="noopener" onclick="go({{l['id']}},'{{l['site_name']|e}}')">Visit</a></div></div>{% endfor %}</div>
<script>
let active=false,t0=0,leftTab=false,iv=null;
async function go(id,name){document.getElementById('fB').style.display='none';document.getElementById('cB').style.display='none';document.getElementById('tS').textContent=name;document.getElementById('tC').textContent='10';document.getElementById('tB').style.display='block';active=true;t0=Date.now();leftTab=false;
try{const r=await fetch('/start-visit/'+id,{method:'POST'});const d=await r.json();if(d.q)document.getElementById('cQ').textContent=d.q;}catch(e){}
clearInterval(iv);iv=setInterval(()=>{if(!active)return clearInterval(iv);const rem=Math.max(0,10-Math.floor((Date.now()-t0)/1000));document.getElementById('tC').textContent=rem;if(rem===0&&leftTab){clearInterval(iv);active=false;document.getElementById('tB').style.display='none';document.getElementById('cB').style.display='block';}},500);}
document.addEventListener('visibilitychange',()=>{if(!active)return;if(document.hidden){leftTab=true;t0=Date.now();}else if(leftTab){const sec=(Date.now()-t0)/1000;active=false;clearInterval(iv);document.getElementById('tB').style.display='none';
if(sec<10){document.getElementById('fB').textContent='❌ Revenu trop tôt ('+sec.toFixed(1)+'s / 10s). Pas de récompense.';document.getElementById('fB').style.display='block';fetch('/cancel-visit',{method:'POST'});}else{document.getElementById('cB').style.display='block';}}});
</script></body></html>"""

TARIFF = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tarif</title><style>{{s}}</style></head><body>
<div class="top"><div><a href="/">Accueil</a><a href="/liens">← Liens</a><a href="/ajouter-lien">Ajouter votre lien</a></div><div>{{u['email']}}</div></div>
<h1>Tarif</h1><div class="wallet"><div>Solde : <strong>{{u['points']}} points</strong>{% if u['lifetime_links'] %} • <strong>À VIE</strong>{% endif %}</div><div>1000 points = 100 vues</div></div>
<div class="grid">{% for t in tariffs %}<div class="vis-card"><div style="font-size:24px;font-weight:bold;color:#38bdf8">{{t.price}}</div><p style="margin:8px 0 14px">{{t.label}}</p><form method="POST" action="/tarif/{{t.id}}"><button class="btn" style="width:100%">Choisir {{t.price}}</button></form></div>{% endfor %}</div></body></html>"""

ADD = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ajouter votre lien</title><style>{{s}}</style></head><body>
<div class="top"><div><a href="/">Accueil</a><a href="/liens">← Liens</a><a href="/tarif">Tarif</a></div><div>{{u['email']}}</div></div>
<h1>Ajouter votre lien</h1>{% if err %}<div class="err">{{err}}</div>{% endif %}
<div class="box"><form method="POST" action="/add"><label>Nom du site</label><input type="text" name="site_name" required><label>URL</label><input type="url" name="url" required><label>Description</label><textarea name="description" rows="2"></textarea>
{% if not u['lifetime_links'] %}<label>Nombre de vues (10 pts/vue, max {{u['points']//10}})</label><input type="number" name="views" min="1" max="{{u['points']//10 if u['points']>=10 else 1}}" value="1" required>{% endif %}
<button class="btn" style="margin-top:12px">Publier</button></form></div></body></html>"""
