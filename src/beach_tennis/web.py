"""Trilingual web page (EN default, PT/ES, localStorage)."""

PAGE = r'''
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ara1726 · Beach Tennis Planner</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 85% -10%,#fb923c33,transparent),linear-gradient(160deg,#070b14,#0d1424 55%,#0a0f1c);color:#e8eefc;min-height:100vh}
.wrap{max-width:1120px;margin:0 auto;padding:28px 18px 40px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:space-between}
h1{font-size:clamp(28px,5vw,46px);margin:0;line-height:1.05}h1 .num{color:#fb923c}
.sub{color:#a9b8d8;font-size:17px;margin:8px 0 0;max-width:640px}
.langs{display:flex;gap:6px;background:#ffffff14;border:1px solid #ffffff22;border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:#c7d3ee;padding:7px 14px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:#fb923c;color:#10131c}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.chip{border:1px solid #fb923c66;color:#fb923c;border-radius:999px;padding:5px 12px;font-size:13px;font-weight:650;background:#ffffff0a}
.grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:18px}@media(max-width:820px){.grid{grid-template-columns:minmax(0,1fr)}}
.card{background:linear-gradient(165deg,#ffffff14,#ffffff08);border:1px solid #ffffff1f;border-radius:22px;padding:20px;backdrop-filter:blur(10px);box-shadow:0 18px 44px #0008;min-width:0}
.card h2{margin:0 0 14px;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#9fb2d8}
.hero-cap{color:#fb923c;font-weight:700;margin:12px 2px 0}
.court{position:relative;height:230px;border-radius:18px;overflow:hidden;border:1px solid #ffffff2a}
.court.sand{background:linear-gradient(90deg,#3a2a16,#6b4a1e 48%,#2a1e10 52%,#5c3f1c),repeating-linear-gradient(0deg,#ffffff10 0 2px,transparent 2px 26px);background-blend-mode:overlay}
.court .net{position:absolute;left:50%;top:0;bottom:0;width:8px;transform:translateX(-50%);background:repeating-linear-gradient(0deg,#fb923c 0 3px,#ffffff55 3px 9px)}
.dot{position:absolute;width:22px;height:22px;border-radius:50%;background:#fb923c;box-shadow:0 0 0 5px #ffffff22,0 6px 16px #000a}
.dot.big{width:30px;height:30px}.d1{left:22%;top:30%}.d2{left:34%;top:64%}.d3{right:34%;top:34%}.d4{right:20%;top:62%}
.wind{position:absolute;top:14px;left:16px;color:#fff;font-weight:800;letter-spacing:.3em;text-shadow:0 2px 8px #000}
.sun{position:absolute;top:10px;right:16px;font-size:30px;color:#fb923c}
.court.wheel{background:radial-gradient(circle at 50% 50%,#fb923c26,#0c1426 62%)}
.zone{position:absolute;width:52px;height:52px;border-radius:50%;border:2px solid #fb923c;background:#101a30;color:#fff;font-size:19px;font-weight:800;cursor:pointer;transform:translate(-50%,-50%)}
.zone:hover,.zone.on{background:#fb923c;color:#10131c}
.z1{left:78%;top:72%}.z2{left:78%;top:28%}.z3{left:50%;top:16%}.z4{left:22%;top:28%}.z5{left:22%;top:72%}.z6{left:50%;top:84%}
.hub{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:42px;color:#fb923c}
.court-svg{width:100%;height:230px;background:linear-gradient(160deg,#3d2a12,#241708);border-radius:18px;border:1px solid #ffffff2a}
.court-svg rect,.court-svg circle,.court-svg path{fill:none;stroke:#f5e7c8;stroke-width:2.5}
.court-svg .rim{stroke:#fb923c;stroke-width:4}.court-svg .player{fill:#fb923c;stroke:#fff}
.court-svg .playpath{stroke:#fb923c;stroke-width:4;stroke-dasharray:9 7;stroke-linecap:round}
.court-svg .screen{stroke:#fff;stroke-width:5;stroke-linecap:round}
.court.heat{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:8px;padding:10px;background:#0c1426}
.cell{display:flex;align-items:center;justify-content:center;border-radius:14px;font-weight:750;color:#0d1322;text-align:center;padding:8px}
.h1{background:#facc15}.h2{background:#fb923c}.h3{background:#f87171}.h4{background:#38bdf8}.h5{background:#fb923c}.h6{background:#facc15}
.fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.field{display:flex;flex-direction:column;gap:6px;font-size:13px;color:#b9c8e8;font-weight:650;min-width:0}
input,select{width:100%;min-width:0;background:#0b1222;color:#fff;border:1px solid #ffffff2e;border-radius:12px;padding:11px 12px;font-size:15px}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.actions button{border:0;border-radius:999px;padding:12px 20px;font-weight:800;cursor:pointer;font-size:15px}
#run{background:#fb923c;color:#10131c}#demoBtn{background:#ffffff16;color:#e8eefc;border:1px solid #ffffff2e}
.big{font-size:clamp(30px,6vw,52px);font-weight:850;color:#fb923c;line-height:1;margin:4px 0 10px;word-break:break-word}
pre{background:#070d1a;border:1px solid #ffffff1c;border-radius:14px;padding:14px;overflow:auto;font-size:12.5px;line-height:1.55;max-height:420px;white-space:pre-wrap;word-break:break-word}
.note{color:#93a7cc;font-size:13.5px;line-height:1.55}footer{color:#7e92ba;font-size:13px;margin-top:20px;text-align:center}
</style></head><body><div class="wrap">
<header><div><h1><span class="num">ara1726</span> Beach Tennis Planner</h1><p class="sub" data-i18n="subtitle"></p></div>
<nav class="langs" aria-label="Language"><button type="button" data-lang="en">EN</button><button type="button" data-lang="pt">PT</button><button type="button" data-lang="es">ES</button></nav></header>
<div class="chips"><span class="chip">18 km/h wind</span><span class="chip">60 min session</span><span class="chip">net focus</span></div>
<div class="grid">
<section class="card"><div class="court sand"><span class="net"></span><span class="dot d1"></span><span class="dot d2"></span><span class="dot d3"></span><span class="dot d4"></span><span class="wind">→ → →</span></div><p class="hero-cap" data-i18n="hero"></p>
<h2 style="margin-top:18px" data-i18n="inputs"></h2><div class="fields"><label class="field"><span data-i18n="f_windKmh">Wind (km/h)</span><input id="in-windKmh" name="windKmh" type="number" step="any" value="18"></label><label class="field"><span data-i18n="f_windDir">Wind direction</span><select id="in-windDir" name="windDir"><option value="head" data-i18n="o_windDir_head">Headwind</option><option value="tail" data-i18n="o_windDir_tail">Tailwind</option><option value="crossLeft" data-i18n="o_windDir_crossLeft" selected>Cross, from left</option><option value="crossRight" data-i18n="o_windDir_crossRight">Cross, from right</option></select></label><label class="field"><span data-i18n="f_level">Level</span><select id="in-level" name="level"><option value="beginner" data-i18n="o_level_beginner">Beginner</option><option value="intermediate" data-i18n="o_level_intermediate" selected>Intermediate</option><option value="advanced" data-i18n="o_level_advanced">Advanced</option></select></label><label class="field"><span data-i18n="f_focus">Session focus</span><select id="in-focus" name="focus"><option value="serve" data-i18n="o_focus_serve">Serve</option><option value="net" data-i18n="o_focus_net" selected>Net play</option><option value="defense" data-i18n="o_focus_defense">Defense</option><option value="transition" data-i18n="o_focus_transition">Transition</option></select></label><label class="field"><span data-i18n="f_minutes">Minutes available</span><input id="in-minutes" name="minutes" type="number" step="any" value="60"></label><label class="field"><span data-i18n="f_sun">Sun</span><select id="in-sun" name="sun"><option value="morning" data-i18n="o_sun_morning">Morning</option><option value="midday" data-i18n="o_sun_midday">Midday</option><option value="late" data-i18n="o_sun_late" selected>Late afternoon</option></select></label></div>
<div class="actions"><button type="button" id="run" data-i18n="run"></button><button type="button" id="demoBtn" data-i18n="demo"></button></div>
<p class="note" data-i18n="note"></p></section>
<section class="card"><h2 data-i18n="result"></h2><div class="big" id="big">—</div><pre id="out">…</pre></section>
</div><footer data-i18n="footer"></footer></div>
<script>
const I18N = {"en": {"run": "Run analysis", "demo": "Load demo", "result": "Result", "inputs": "Your inputs", "loading": "Working…", "error": "Could not run: ", "footer": "Local and private · 127.0.0.1 only · no account, no cloud, no telemetry", "note": "Planning aid only — not medical or professional coaching advice. Warm up, respect pain and local rules, and check official sources for competition decisions.", "subtitle": "Read the wind before it reads your toss.", "hero": "Sand court · net line · wind drift", "f_windKmh": "Wind (km/h)", "f_windDir": "Wind direction", "o_windDir_head": "Headwind", "o_windDir_tail": "Tailwind", "o_windDir_crossLeft": "Cross, from left", "o_windDir_crossRight": "Cross, from right", "f_level": "Level", "o_level_beginner": "Beginner", "o_level_intermediate": "Intermediate", "o_level_advanced": "Advanced", "f_focus": "Session focus", "o_focus_serve": "Serve", "o_focus_net": "Net play", "o_focus_defense": "Defense", "o_focus_transition": "Transition", "f_minutes": "Minutes available", "f_sun": "Sun", "o_sun_morning": "Morning", "o_sun_midday": "Midday", "o_sun_late": "Late afternoon"}, "pt": {"run": "Executar análise", "demo": "Carregar demo", "result": "Resultado", "inputs": "Seus dados", "loading": "Processando…", "error": "Não foi possível executar: ", "footer": "Local e privado · só 127.0.0.1 · sem conta, sem nuvem, sem telemetria", "note": "Apenas apoio de planejamento — não é orientação médica nem de treinador profissional. Aqueça, respeite a dor e as regras locais e confira fontes oficiais para decisões de competição.", "subtitle": "Leia o vento antes que ele leia seu saque.", "hero": "Quadra de areia · rede · deriva do vento", "f_windKmh": "Vento (km/h)", "f_windDir": "Direção do vento", "o_windDir_head": "Contra o vento", "o_windDir_tail": "A favor", "o_windDir_crossLeft": "Cruzado, da esquerda", "o_windDir_crossRight": "Cruzado, da direita", "f_level": "Nível", "o_level_beginner": "Iniciante", "o_level_intermediate": "Intermediário", "o_level_advanced": "Avançado", "f_focus": "Foco da sessão", "o_focus_serve": "Saque", "o_focus_net": "Jogo de rede", "o_focus_defense": "Defesa", "o_focus_transition": "Transição", "f_minutes": "Minutos disponíveis", "f_sun": "Sol", "o_sun_morning": "Manhã", "o_sun_midday": "Meio-dia", "o_sun_late": "Fim de tarde"}, "es": {"run": "Ejecutar análisis", "demo": "Cargar demo", "result": "Resultado", "inputs": "Tus datos", "loading": "Procesando…", "error": "No se pudo ejecutar: ", "footer": "Local y privado · solo 127.0.0.1 · sin cuenta, sin nube, sin telemetría", "note": "Solo apoyo de planificación — no es consejo médico ni de entrenador profesional. Calienta, respeta el dolor y las reglas locales y consulta fuentes oficiales para decisiones de competición.", "subtitle": "Lee el viento antes de que lea tu saque.", "hero": "Cancha de arena · red · deriva del viento", "f_windKmh": "Viento (km/h)", "f_windDir": "Dirección del viento", "o_windDir_head": "Viento en contra", "o_windDir_tail": "A favor", "o_windDir_crossLeft": "Cruzado, desde la izquierda", "o_windDir_crossRight": "Cruzado, desde la derecha", "f_level": "Nivel", "o_level_beginner": "Principiante", "o_level_intermediate": "Intermedio", "o_level_advanced": "Avanzado", "f_focus": "Enfoque de la sesión", "o_focus_serve": "Saque", "o_focus_net": "Juego de red", "o_focus_defense": "Defensa", "o_focus_transition": "Transición", "f_minutes": "Minutos disponibles", "f_sun": "Sol", "o_sun_morning": "Mañana", "o_sun_midday": "Mediodía", "o_sun_late": "Tarde"}};
const ENDPOINT = "/api/plan";
let lang = localStorage.getItem("ara1726-lang") || "en";
if (!I18N[lang]) lang = "en";
function applyLang(next) {
  lang = I18N[next] ? next : "en";
  localStorage.setItem("ara1726-lang", lang);
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  document.querySelectorAll("[data-i18n]").forEach(function(el) {
    const v = I18N[lang][el.getAttribute("data-i18n")];
    if (v) el.textContent = v;
  });
  document.querySelectorAll("[data-lang]").forEach(function(b) {
    b.classList.toggle("on", b.getAttribute("data-lang") === lang);
  });
}
document.querySelectorAll("[data-lang]").forEach(function(b) {
  b.addEventListener("click", function() { applyLang(b.getAttribute("data-lang")); });
});
document.querySelectorAll("[data-rot]").forEach(function(b) {
  b.addEventListener("click", function() {
    const sel = document.getElementById("in-rotation");
    if (sel) sel.value = b.getAttribute("data-rot");
    document.querySelectorAll("[data-rot]").forEach(function(x) { x.classList.toggle("on", x === b); });
  });
});
function collect() {
  const data = {};
  document.querySelectorAll("[name]").forEach(function(el) {
    data[el.name] = el.type === "number" ? Number(el.value) : el.value;
  });
  return data;
}
function show(obj) {
  document.getElementById("out").textContent = JSON.stringify(obj, null, 2);
  let big = "—";
  Object.keys(obj).forEach(function(k) {
    if (big === "—" && typeof obj[k] === "number") big = k + ": " + obj[k];
  });
  document.getElementById("big").textContent = big;
}
async function call(path, opts) {
  document.getElementById("out").textContent = I18N[lang].loading;
  try {
    const r = await fetch(path, opts);
    const obj = await r.json();
    if (!r.ok) throw new Error(obj.error || r.status);
    show(obj);
  } catch (e) {
    document.getElementById("out").textContent = I18N[lang].error + e.message;
    document.getElementById("big").textContent = "—";
  }
}
document.getElementById("run").addEventListener("click", function() {
  call(ENDPOINT, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(collect())});
});
document.getElementById("demoBtn").addEventListener("click", function() { call("/api/demo"); });
applyLang(lang);
call("/api/demo");
</script></body></html>
'''
