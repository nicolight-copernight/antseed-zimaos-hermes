import base64, hmac, html, json, os, re, shutil, threading, time, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>AntSeed</title>
<link rel="icon" type="image/png" href="https://antseed.com/brand/downloads/antseed-ants-token.png">
<style>
body{font-family:system-ui,sans-serif;background:#0f1312;color:#eceee9;margin:0;padding:24px}
.card{max-width:820px;margin:auto;background:#181d1b;border-radius:16px;padding:24px}
.green{color:#98c463}.muted{color:#9aa39d}img{width:72px;height:72px;border-radius:16px;float:right}
button{background:#98c463;border:0;border-radius:10px;padding:12px 18px;font-size:16px;cursor:pointer;margin:6px 6px 6px 0}
pre{background:#0f1312;border-radius:10px;padding:14px;white-space:pre-wrap;word-break:break-word}
table{width:100%;border-collapse:collapse}td,th{padding:8px;border-bottom:1px solid #2a322e;text-align:left}
</style></head><body><div class="card">
<img src="https://antseed.com/brand/downloads/antseed-ants-token.png" alt="AntSeed">
<h1>AntSeed</h1>
<span style="float:right"><span title="Idioma / Language / 语言" style="font-size:20px;vertical-align:middle">🌐</span>
<select id="idioma" onchange="cambiarIdioma(this.value)" style="padding:8px;border-radius:10px">
<option value="es">Español</option><option value="en">English</option><option value="zh">简体中文</option></select></span><p class="muted" id="t-sub">Solo modelos gratis en vivo · topes 0 USD · elegí principal y hasta 6 respaldos para Hermes</p>
<p><span id="t-estado">Estado</span>: <b id="estado" class="green">__ESTADO__</b> · <span id="actualizado" class="muted">__ACTUALIZADO__</span></p>
<table><thead><tr><th id="t-principal">Principal</th><th id="t-respaldo">Respaldo</th><th id="t-modelo">Modelo gratis</th><th id="t-proveedor">Proveedor</th></tr></thead>
<tbody id="modelos">__FILAS__</tbody></table>
<button id="t-aplicar" onclick="aplicar()">Aplicar a Hermes</button>
<button id="t-mejores" onclick="mejores()">Elegir los mejores automáticamente</button>
<select id="probar-modelo" style="padding:12px;border-radius:10px;font-size:16px">__OPCIONES__</select>
<button id="t-probar" onclick="probar()">Probar este modelo</button>
<button id="t-probar-todos" onclick="probarTodos()">Probar todos los seleccionados</button>
<div id="avisos">__AVISOS__</div>
<h3 id="t-notif">Notificaciones (opcional)</h3>
<p class="muted" id="t-notif-desc">Gotify: URL de tu Gotify y su token. ntfy: URL del servidor y el tema como clave. Te avisamos si un modelo seleccionado deja de ofrecerse gratis.</p>
<select id="notif-tipo" style="padding:10px;border-radius:10px"><option value="gotify">Gotify</option><option value="ntfy">ntfy</option></select>
<input id="notif-url" placeholder="http://192.168.1.10:6730" style="padding:10px;border-radius:10px;width:260px">
<input id="notif-clave" placeholder="token o tema" style="padding:10px;border-radius:10px;width:200px">
<button id="t-guardar-notif" onclick="guardarNotif()">Guardar y probar aviso</button>
<pre id="salida">Sin cambios todavía.</pre>
<p class="muted" id="t-api">API local 127.0.0.1:8377 · Interfaz 8378 · La lista se refresca sola cada 1 hora. · v1.3.0</p>
<p class="muted" style="text-align:center;margin-top:28px"><span id="t-hecho">Hecho con ❤️ por Nicolight Copernight</span><br><span id="t-lugar">San Salvador, El Salvador</span></p>
</div><script>
let modelos=[];
let idiomaActual='__IDIOMA__';const T={es:{sub:'Solo modelos gratis en vivo · topes 0 USD · elegí principal y hasta 6 respaldos para Hermes',estado:'Estado',principal:'Principal',respaldo:'Respaldo',modelo:'Modelo gratis',proveedor:'Proveedor',aplicar:'Aplicar a Hermes',mejores:'Elegir los mejores automáticamente',probar:'Probar este modelo',probarTodos:'Probar todos los seleccionados',notif:'Notificaciones (opcional)',notifDesc:'Gotify: URL de tu Gotify y su token. ntfy: URL del servidor y el tema como clave. Te avisamos si un modelo seleccionado deja de ofrecerse gratis.',guardar:'Guardar y probar aviso',activo:'activo',sinRespuesta:'sin respuesta de AntSeed',reintentando:'reintentando…',listaDe:'lista actualizada a las ',api:'API local 127.0.0.1:8377 · Interfaz 8378 · La lista se refresca sola cada 1 hora. · v1.3.0',hecho:'Hecho con ❤️ por Nicolight Copernight',lugar:'San Salvador, El Salvador'},
en:{sub:'Free models only, live · 0 USD caps · pick a primary and up to 6 fallbacks for Hermes',estado:'Status',principal:'Primary',respaldo:'Fallback',modelo:'Free model',proveedor:'Provider',aplicar:'Apply to Hermes',mejores:'Pick the best automatically',probar:'Test this model',probarTodos:'Test all selected',notif:'Notifications (optional)',notifDesc:'Gotify: your Gotify URL and its token. ntfy: server URL and the topic as the key. We notify you if a selected model stops being offered for free.',guardar:'Save and test notification',activo:'active',sinRespuesta:'no response from AntSeed',reintentando:'retrying…',listaDe:'list updated at ',api:'Local API 127.0.0.1:8377 · Interface 8378 · The list refreshes itself every 1 hour. · v1.3.0',hecho:'Made with ❤️ by Nicolight Copernight',lugar:'San Salvador, El Salvador'},
zh:{sub:'仅实时免费模型 · 上限 0 美元 · 为 Hermes 选择一个主模型和最多 6 个备用模型',estado:'状态',principal:'主模型',respaldo:'备用',modelo:'免费模型',proveedor:'提供者',aplicar:'应用到 Hermes',mejores:'自动选择最佳模型',probar:'测试此模型',probarTodos:'测试所有已选模型',notif:'通知（可选）',notifDesc:'Gotify：你的 Gotify 地址及其令牌。ntfy：服务器地址，并以主题作为密钥。如果已选模型不再免费提供，我们会通知你。',guardar:'保存并测试通知',activo:'运行中',sinRespuesta:'AntSeed 无响应',reintentando:'正在重试…',listaDe:'列表更新于 ',api:'本地 API 127.0.0.1:8377 · 界面 8378 · 列表每小时自动刷新。· v1.3.0',hecho:'由 Nicolight Copernight 用 ❤️ 制作',lugar:'圣萨尔瓦多，萨尔瓦多'}};
async function cambiarIdioma(l){idiomaActual=l;let t=T[l];document.getElementById('t-sub').textContent=t.sub;
document.getElementById('t-estado').textContent=t.estado;document.getElementById('t-principal').textContent=t.principal;
document.getElementById('t-respaldo').textContent=t.respaldo;document.getElementById('t-modelo').textContent=t.modelo;
document.getElementById('t-proveedor').textContent=t.proveedor;document.getElementById('t-aplicar').textContent=t.aplicar;
document.getElementById('t-probar').textContent=t.probar;document.getElementById('t-probar-todos').textContent=t.probarTodos;
document.getElementById('t-notif').textContent=t.notif;document.getElementById('t-guardar-notif').textContent=t.guardar;
document.getElementById('t-mejores').textContent=t.mejores;document.getElementById('t-notif-desc').textContent=t.notifDesc;
document.getElementById('t-api').textContent=t.api;document.getElementById('t-hecho').textContent=t.hecho;document.getElementById('t-lugar').textContent=t.lugar;cargar();
await fetch('/api/idioma',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({idioma:l})});}
async function cargar(){
 try{
  let c=new AbortController();let t=setTimeout(()=>c.abort(),8000);
  let r=await fetch('/api/modelos',{signal:c.signal});clearTimeout(t);
  let d=await r.json();modelos=d.modelos||[];
  document.getElementById('estado').textContent=d.ok?T[idiomaActual].activo:T[idiomaActual].sinRespuesta;
  document.getElementById('actualizado').textContent=d.actualizado?(T[idiomaActual].listaDe+d.actualizado):'';
  let sel=d.seleccion||{};let tb=document.getElementById('modelos');tb.innerHTML='';
  let filas=modelos.length?modelos:[sel.principal,...(sel.respaldos||[])].filter(Boolean).map(m=>({modelo:m,proveedor:'preseleccionado'}));
  filas.forEach(m=>{
   let tr=document.createElement('tr');
   tr.innerHTML='<td><input type="radio" name="principal" value="'+m.modelo+'"'+(sel.principal===m.modelo?' checked':'')+'></td>'+
   '<td><input type="checkbox" class="respaldo" value="'+m.modelo+'"'+((sel.respaldos||[]).includes(m.modelo)?' checked':'')+'></td>'+
   '<td>'+m.modelo+'</td><td class="muted">'+m.proveedor+'</td>';
   tb.appendChild(tr);});
  if(!filas.length)tb.innerHTML='<tr><td colspan="4">No hay modelos gratis en la lista todavía. Esperá el refresco.</td></tr>';
 }catch(e){
  document.getElementById('estado').textContent=T[idiomaActual].reintentando;
  document.getElementById('modelos').innerHTML='<tr><td colspan="4">La interfaz no respondió. Reintento solo en 5 segundos…</td></tr>';
  setTimeout(()=>cargar().then(refrescarDesplegable),5000);
 }
}
async function aplicar(){
 let p=document.querySelector('input[name=principal]:checked');
 let resp=[...document.querySelectorAll('.respaldo:checked')].map(x=>x.value).filter(x=>!p||x!==p.value);
 let s=document.getElementById('salida');
 if(!p){s.textContent='Elegí un modelo principal.';return;}
 if(resp.length>6){s.textContent='Máximo 6 respaldos. Marcaste '+resp.length+'.';return;}
 s.textContent='Aplicando…';
 let r=await fetch('/api/aplicar',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({principal:p.value,respaldos:resp})});
 s.textContent=JSON.stringify(await r.json(),null,2);
}
function seleccionados(){let p=document.querySelector('input[name=principal]:checked');
 let resp=[...document.querySelectorAll('.respaldo:checked')].map(x=>x.value);
 return [...new Set([...(p?[p.value]:[]),...resp])];}
function refrescarDesplegable(){let sel=document.getElementById('probar-modelo');let prev=sel.value;
 sel.innerHTML='';seleccionados().forEach(m=>{let o=document.createElement('option');o.value=m;o.textContent=m;sel.appendChild(o);});
 if(prev)sel.value=prev;
 let nombres=modelos.map(m=>m.modelo);let faltan=seleccionados().filter(m=>nombres.length&&!nombres.includes(m));
 document.getElementById('avisos').innerHTML=faltan.length?('<p style="color:#e0a458">⚠ Ya no se ofrece gratis: '+faltan.join(', ')+'. Elegí otro y aplicá de nuevo.</p>'):'';}
document.addEventListener('change',refrescarDesplegable);
async function probar(){let s=document.getElementById('salida');let m=document.getElementById('probar-modelo').value;
 s.textContent='Probando '+m+'…';
 let r=await fetch('/api/probar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({modelo:m})});
 s.textContent=m+': '+JSON.stringify(await r.json(),null,2);}
async function probarTodos(){let s=document.getElementById('salida');s.textContent='';
 for(let m of seleccionados()){s.textContent+='Probando '+m+'…\\n';
  try{let r=await fetch('/api/probar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({modelo:m})});
   let d=await r.json();s.textContent+=m+': '+(d.respuesta?('OK · costo '+d.costo_estimado):('FALLA · '+(d.error||'sin respuesta')))+'\\n';}
  catch(e){s.textContent+=m+': FALLA · '+e+'\\n';}}}
async function mejores(){let s=document.getElementById('salida');
 s.textContent='Probando modelos gratis y midiendo velocidad… puede tardar unos minutos.';
 let r=await fetch('/api/mejores',{method:'POST'});let d=await r.json();
 s.textContent=JSON.stringify(d,null,2);cargar().then(refrescarDesplegable);}
async function guardarNotif(){let s=document.getElementById('salida');
 let body={tipo:document.getElementById('notif-tipo').value,url:document.getElementById('notif-url').value,clave:document.getElementById('notif-clave').value};
 let r=await fetch('/api/notificaciones',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 s.textContent=JSON.stringify(await r.json(),null,2);}
document.getElementById('idioma').value=idiomaActual;if(idiomaActual!=='es'){cambiarIdioma(idiomaActual);}refrescarDesplegable();cargar().then(refrescarDesplegable);
</script></body></html>"""

FREE_FILE = "/data/modelos-gratis.json"
SEL_FILE = "/data/seleccion-hermes.json"
HERMES_CFG = "/hermes-config.yaml"
DEFAULT_SEL = {"principal": "deepseek-v4-flash",
               "respaldos": ["glm-5.3-flash", "deepseek-v4.1-flash", "gpt-oss-120b",
                             "qwen3-235b-instruct", "gemma-4-e4b", "mistral-nemo"]}

def free_models():
    try:
        data = json.load(open(FREE_FILE))
    except Exception:
        return [], None
    found = {}
    for peer in data.get("peers", []):
        for prov, pricing in (peer.get("providerPricing") or {}).items():
            for name, price in (pricing.get("services") or {}).items():
                if not isinstance(price, dict):
                    continue
                i = price.get("inputUsdPerMillion", price.get("i"))
                o = price.get("outputUsdPerMillion", price.get("o"))
                bad=("staker","video","image","audio","tts","stt","embed","flux","seedance","happy","wan-","wan/")
                chat=("deepseek","glm-","gpt-oss","qwen","gemma","llama","mistral","minimax-m","mimo","intellect")
                if i == 0 and o == 0 and name.lower().startswith(chat) and not any(b in name.lower() for b in bad):
                    found.setdefault(name, peer.get("displayName") or prov)
    models = [{"modelo": k, "proveedor": v} for k, v in sorted(found.items())]
    mtime = os.path.getmtime(FREE_FILE)
    import datetime
    try:
        from zoneinfo import ZoneInfo
        when = datetime.datetime.fromtimestamp(mtime, ZoneInfo(os.environ.get("TZ", "America/Guatemala"))).strftime("%H:%M")
    except Exception:
        when = datetime.datetime.fromtimestamp(mtime).strftime("%H:%M")
    return models, when

def selection():
    try:
        return json.load(open(SEL_FILE))
    except Exception:
        return DEFAULT_SEL

def call(path, data=None, timeout=60):
    req = urllib.request.Request("http://127.0.0.1:8377" + path,
        data=json.dumps(data).encode() if data else None,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())

def apply_hermes(sel):
    text = open(HERMES_CFG).read()
    shutil.copy(HERMES_CFG, HERMES_CFG + ".antes-ui")
    text = re.sub(r'(?m)^(\s*default:\s*)"[^"]*"', r'\1"' + sel["principal"] + '"', text, count=1)
    block = "fallback_providers:\n" + "".join(
        f'- provider: custom\n  model: {m}\n  base_url: http://127.0.0.1:8377/v1\n'
        for m in sel["respaldos"])
    pat = r"(?m)^fallback_providers:\n(?:\s*- provider:.*\n(?:\s+.*\n)*)*"
    if re.search(pat, text):
        text = re.sub(pat, block, text, count=1)
    else:
        text = text.rstrip() + "\n" + block
    open(HERMES_CFG, "w").write(text)
    json.dump(sel, open(SEL_FILE, "w"))

NOTIF_FILE = "/data/notificaciones.json"
def lang():
    try:
        return json.load(open("/data/idioma.json")).get("idioma", "es")
    except Exception:
        return "es"

def notify(title, message):
    try:
        cfg = json.load(open(NOTIF_FILE))
    except Exception:
        return False, "sin configuracion de notificaciones"
    try:
        if cfg.get("tipo") == "ntfy":
            req = urllib.request.Request(cfg["url"].rstrip("/") + "/" + urllib.parse.quote(cfg["clave"]),
                data=message.encode(), headers={"Title": title})
        else:
            req = urllib.request.Request(cfg["url"].rstrip("/") + "/message",
                data=json.dumps({"title": title, "message": message, "priority": 5}).encode(),
                headers={"Content-Type": "application/json", "X-Gotify-Key": cfg["clave"]})
        with urllib.request.urlopen(req, timeout=15) as r:
            return True, "HTTP " + str(r.status)
    except Exception as e:
        return False, str(e)

def watch_models():
    warned = set()
    while True:
        time.sleep(3600)
        try:
            models, _ = free_models()
            names = {m["modelo"] for m in models}
            sel = selection()
            chosen = [sel["principal"]] + list(sel.get("respaldos") or [])
            missing = [m for m in chosen if names and m not in names and m not in warned]
            if missing:
                if lang() == "en":
                    notify("AntSeed: model no longer free",
                           "No longer offered free: " + ", ".join(missing) + ". Pick another one in the AntSeed interface.")
                else:
                    notify("AntSeed: modelo ya no gratis",
                           "Ya no se ofrece gratis: " + ", ".join(missing) + ". Elegi otro en la interfaz de AntSeed.")
                warned.update(missing)
            warned.intersection_update(chosen)
        except Exception:
            pass

def pick_best():
    models, _ = free_models()
    results = []
    def test(name):
        start = time.time()
        try:
            req = urllib.request.Request("http://127.0.0.1:8377/v1/chat/completions",
                data=json.dumps({"model": name, "messages": [{"role": "user", "content": "Responde solo OK"}], "max_tokens": 5}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=25) as r:
                d = json.loads(r.read())
            cost = (d.get("usage") or {}).get("estimated_cost")
            if cost not in (0, 0.0, None):
                return
            results.append((round(time.time() - start, 1), name))
        except Exception:
            pass
    threads = []
    for m in models:
        t = threading.Thread(target=test, args=(m["modelo"],))
        t.start(); threads.append(t)
        if len(threads) >= 5:
            for x in threads: x.join()
            threads = []
    for x in threads: x.join()
    results.sort()
    chosen = [name for _, name in results[:7]]
    if not chosen:
        raise ValueError("ningun modelo gratis respondio")
    sel = {"principal": chosen[0], "respaldos": chosen[1:]}
    apply_hermes(sel)
    return {"principal": sel["principal"], "respaldos": sel["respaldos"],
            "tiempos_segundos": {name: secs for secs, name in results[:7]}}

def initial_pick():
    # Solo en instalacion inicial: si aun no hay seleccion guardada.
    for _ in range(60):
        if os.path.exists(SEL_FILE):
            return
        models, _ = free_models()
        if models:
            try:
                pick_best()
            except Exception:
                pass
            return
        time.sleep(30)

def render_page():
    models, when = free_models()
    sel = selection()
    try:
        call("/v1/models", timeout=3); estado = "activo"
    except Exception:
        estado = "sin respuesta de AntSeed"
    elegidos_todos = [m for m in [sel.get("principal")] + list(sel.get("respaldos") or []) if m]
    en_lista = {m["modelo"] for m in models}
    faltan = [m for m in elegidos_todos if models and m not in en_lista]
    filas = list(models) + [{"modelo": m, "proveedor": "ya no se ofrece gratis"} for m in faltan]
    if not filas:
        filas = [{"modelo": m, "proveedor": "preseleccionado"} for m in elegidos_todos]
    avisos = ""
    if faltan:
        avisos = ("<p style=\"color:#e0a458\">⚠ Ya no se ofrece gratis: "
                  + html.escape(", ".join(faltan)) + ". Elegí otro y aplicá de nuevo.</p>")
    rows = ""
    for m in filas:
        nombre = html.escape(m["modelo"], quote=True)
        rows += ("<tr><td><input type=\"radio\" name=\"principal\" value=\"" + nombre + "\""
                 + (" checked" if sel.get("principal") == m["modelo"] else "") + "></td>"
                 "<td><input type=\"checkbox\" class=\"respaldo\" value=\"" + nombre + "\""
                 + (" checked" if m["modelo"] in (sel.get("respaldos") or []) else "") + "></td>"
                 "<td>" + html.escape(m["modelo"]) + "</td>"
                 "<td class=\"muted\">" + html.escape(str(m.get("proveedor") or "")) + "</td></tr>")
    if not rows:
        rows = "<tr><td colspan=\"4\">No hay modelos gratis en la lista todavía. Esperá el refresco.</td></tr>"
    elegidos = [m for m in [sel.get("principal")] + list(sel.get("respaldos") or []) if m]
    opciones = "".join("<option value=\"" + html.escape(m, quote=True) + "\">"
                       + html.escape(m) + "</option>" for m in dict.fromkeys(elegidos))
    return (PAGE.replace("__ESTADO__", estado)
                .replace("__ACTUALIZADO__", ("lista actualizada a las " + when) if when else "")
                .replace("__FILAS__", rows)
                .replace("__AVISOS__", avisos)
                .replace("__OPCIONES__", opciones)
                .replace("__IDIOMA__", lang() if lang() in ("es", "en", "zh") else "es"))

UI_USER = os.environ.get("ANTSEED_UI_USER", "antseed")
UI_PASS = os.environ.get("ANTSEED_UI_PASS", "cambiar-esta-clave")

class H(BaseHTTPRequestHandler):
    def autorizado(self):
        if UI_PASS in ("", "cambiar-esta-clave"):
            return True
        cab = self.headers.get("Authorization", "")
        if not cab.startswith("Basic "):
            return False
        try:
            usuario, _, clave = base64.b64decode(cab[6:]).decode().partition(":")
        except Exception:
            return False
        return hmac.compare_digest(usuario, UI_USER) and hmac.compare_digest(clave, UI_PASS)
    def pedir_login(self):
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="AntSeed"')
        self.send_header("Content-Length", "0")
        self.end_headers()
    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if not self.autorizado():
            self.pedir_login(); return
        if self.path == "/api/modelos":
            models, when = free_models()
            try:
                call("/v1/models", timeout=3); ok = True
            except Exception:
                ok = False
            self.send_json({"ok": ok, "modelos": models, "actualizado": when,
                            "seleccion": selection()})
            return
        body = render_page().encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        if not self.autorizado():
            self.pedir_login(); return
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        if self.path == "/api/aplicar":
            try:
                sel = json.loads(raw)
                models, _ = free_models()
                names = {m["modelo"] for m in models}
                chosen = [sel["principal"]] + list(sel.get("respaldos") or [])
                if len(sel.get("respaldos") or []) > 6:
                    raise ValueError("maximo 6 respaldos")
                if len(set(chosen)) != len(chosen):
                    raise ValueError("modelos repetidos")
                bad = [m for m in chosen if names and m not in names]
                if bad:
                    raise ValueError("no estan en la lista gratis: " + ", ".join(bad))
                apply_hermes({"principal": sel["principal"],
                              "respaldos": list(sel.get("respaldos") or [])})
                self.send_json({"aplicado": True, "principal": sel["principal"],
                                "respaldos": sel.get("respaldos") or [],
                                "nota": "Hermes lee la nueva cadena; si no la toma al instante, reinicia solo Hermes desde su icono."})
            except Exception as e:
                self.send_json({"error": str(e)}, 400)
            return
        if self.path == "/api/mejores":
            try:
                self.send_json(pick_best())
            except Exception as e:
                self.send_json({"error": str(e)}, 502)
            return
        if self.path == "/api/idioma":
            try:
                idioma = json.loads(raw).get("idioma")
                if idioma not in ("es", "en", "zh"):
                    raise ValueError("idioma")
                json.dump({"idioma": idioma}, open("/data/idioma.json", "w"))
                self.send_json({"idioma": idioma})
            except Exception as e:
                self.send_json({"error": str(e)}, 400)
            return
        if self.path == "/api/notificaciones":
            try:
                cfg = json.loads(raw)
                if cfg.get("tipo") not in ("gotify", "ntfy") or not cfg.get("url") or not cfg.get("clave"):
                    raise ValueError("faltan tipo, URL o clave")
                if not str(cfg["url"]).startswith(("http://", "https://")):
                    raise ValueError("la URL debe empezar con http:// o https://")
                cfg["url"] = str(cfg["url"]).rstrip("/")
                json.dump(cfg, open(NOTIF_FILE, "w"))
                ok, detalle = notify("AntSeed", "Notifications on. I will warn you if a model stops being offered free." if lang() == "en" else "Notificaciones activas. Te avisare si un modelo deja de ofrecerse gratis.")
                self.send_json({"guardado": True, "aviso_de_prueba": ok, "detalle": detalle})
            except Exception as e:
                self.send_json({"error": str(e)}, 400)
            return
        if self.path == "/api/probar":
            try:
                sel = selection()
                wanted = json.loads(raw or b"{}").get("modelo") or sel["principal"]
                d = call("/v1/chat/completions", {"model": wanted,
                    "messages": [{"role": "user", "content": "Responde solo ANTSEED_OK"}],
                    "max_tokens": 20})
                self.send_json({"respuesta": d["choices"][0]["message"]["content"],
                                "modelo": d.get("model"),
                                "costo_estimado": d.get("usage", {}).get("estimated_cost")})
            except Exception as e:
                self.send_json({"error": str(e)}, 502)
            return
        self.send_json({"error": "no"}, 404)
    def log_message(self, fmt, *args):
        print(time.strftime("%H:%M:%S"), self.client_address[0], fmt % args,
              self.headers.get("User-Agent", "")[:60], flush=True)

threading.Thread(target=watch_models, daemon=True).start()
threading.Thread(target=initial_pick, daemon=True).start()
ThreadingHTTPServer(("0.0.0.0", 8378), H).serve_forever()
