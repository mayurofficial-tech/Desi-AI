import json
import streamlit.components.v1 as components

CSS = """<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Noto+Sans+Devanagari:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{--e:cubic-bezier(.22,1,.36,1)}
body{margin:0;padding:24px;font-family:Inter,'Noto Sans Devanagari',sans-serif;text-align:center;color:#f5f5f7;background:#17181c;border:1px solid #2a2c33;border-radius:24px;animation:in .7s var(--e)}
@keyframes in{from{opacity:0;transform:translateY(12px)}}
#big{position:relative;width:180px;height:180px;margin:4px auto 16px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:700;background:#1f2127;box-shadow:inset 0 0 0 1px #33363f;transition:box-shadow .6s var(--e)}
#big::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid #7c8cff;opacity:0}
.live #big::after{animation:breathe 2.4s var(--e) infinite}
@keyframes breathe{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(1.18)}}
#msg{font-size:18px;font-weight:600;min-height:28px;margin:14px 0}
.meter{height:6px;background:#2a2c33;border-radius:9px;overflow:hidden}
#bar{height:100%;width:100%;background:#7c8cff;transform-origin:left;transform:scaleX(0);transition:transform .5s var(--e)}
#cam canvas{width:100%;max-width:320px;border-radius:16px;animation:in .8s var(--e)}
button{font:600 16px Inter,'Noto Sans Devanagari',sans-serif;padding:12px 26px;margin:14px 4px 0;border:0;border-radius:12px;color:#111;background:#f5f5f7;cursor:pointer;transition:transform .25s var(--e),opacity .25s}
button:hover{opacity:.88}
button:active{transform:scale(.96)}
button:disabled{opacity:.35}
details,p{color:#a1a1aa;font-size:14px}
input{accent-color:#7c8cff;vertical-align:middle}
.dot{position:fixed;width:8px;height:8px;border-radius:50%;pointer-events:none}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@property --p{syntax:'<percentage>';inherits:false;initial-value:0%}
body{background:linear-gradient(160deg,#1b1d2e,#12131a 60%,#1d1530)}
#big{background:radial-gradient(#1f2030 62%,transparent 63%),conic-gradient(#5eead4,#7c8cff,#e879f9 var(--p),#2a2c3a var(--p));transition:--p .7s var(--e);filter:drop-shadow(0 0 22px #7c8cff66);text-shadow:0 0 24px #7c8cff}
#boom{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;font-size:72px;font-weight:700;background:#0b0b14d9;pointer-events:none;opacity:0;z-index:5}
#wave{width:100%;height:70px}
#log{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:12px}
#log b{padding:6px 12px;border-radius:99px;background:#ffffff14;border:1px solid #ffffff22;animation:in .5s var(--e)}
body{box-sizing:border-box;padding:16px}
#big{width:132px;height:132px;font-size:38px;margin:4px auto 12px}
#cam canvas{display:block;margin:0 auto;max-width:min(100%,300px)}
#pad{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:14px}
#pad button{margin:0;padding:10px 4px;font-size:14px;color:#f5f5f7;background:#ffffff14;border:1px solid #ffffff22}
#log{flex-wrap:nowrap;overflow-x:auto;justify-content:safe center}
#log b{white-space:nowrap}
#wave{display:block}
</style>"""

COMMON = """
const $ = id => document.getElementById(id);
const E="cubic-bezier(.22,1,.36,1)", calm=matchMedia("(prefers-reduced-motion: reduce)").matches;
function pop(t){const b=$("big");b.textContent=t;if(!calm)b.animate([{transform:"scale(.9)",opacity:.4},{transform:"scale(1)",opacity:1}],{duration:600,easing:E});}
function party(){if(calm)return;const r=$("big").getBoundingClientRect();for(let i=0;i<70;i++){const d=document.createElement("i");d.className="dot";d.style.background=["#7c8cff","#5eead4","#fbbf24"][i%3];d.style.left=r.left+r.width/2+"px";d.style.top=r.top+r.height/2+"px";document.body.appendChild(d);const a=i/70*2*Math.PI;d.animate([{transform:"translate(0,0) scale(1)",opacity:1},{transform:`translate(${Math.cos(a)*(90+Math.random()*170)}px,${Math.sin(a)*(90+Math.random()*260)}px) scale(.2)`,opacity:0}],{duration:1500,easing:E,fill:"forwards"}).onfinish=()=>d.remove();}}
function ring(v){$("big").style.setProperty("--p",Math.min(100,v)+"%");}
function boom(t){let o=$("boom");if(!o){o=document.createElement("div");o.id="boom";document.body.appendChild(o);}o.textContent=t;if(!calm)o.animate([{opacity:0,transform:"scale(1.6)",filter:"blur(12px)"},{opacity:1,transform:"scale(1)",filter:"blur(0)",offset:.2},{opacity:1,offset:.75},{opacity:0,transform:"scale(.9)"}],{duration:1600,easing:E});}
function chip(t){const b=document.createElement("b");b.textContent=t;$("log").appendChild(b);}
function say(t){speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang=T.voice;speechSynthesis.speak(u);}
const best = p => p.reduce((a,b)=>b.probability>a.probability?b:a);
"""

TF = "https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@1.3.1/dist/tf.min.js"
TM = "https://teachablemachine.withgoogle.com/models/"

def render(body, lib, js, data, height):
    scripts = f'<script src="{TF}"></script><script src="https://cdn.jsdelivr.net/npm/{lib}"></script>'
    start = f"const T={json.dumps(data)};"
    components.html(CSS + body + scripts + "<script>" + start + COMMON + js + "</script>", height=height)

def seeti(T):
    body = f"""<div id="big">0</div><canvas id="wave" width="600" height="140"></canvas><div id="msg">{T['press']}</div><div class="meter"><div id="bar"></div></div>
<p>{T['limit']}: <b id="lv">85</b>% <input type="range" id="lim" min="50" max="99" value="85"></p>
<details><summary>{T['adv']}</summary><select id="cls"></select></details>
<button id="go" disabled>{T['start']}</button>"""
    js = """
let rec, audio, count=0, hits=0, quiet=0, last=-Infinity, ready=true, running=false, limit=.85, frames=0, noise=0;
const URL_="%sTCcbRU42N/", GAP=T.gap*1000;
function setLimit(v){limit=v/100;$("lim").value=v;$("lv").textContent=v;}
$("lim").oninput=e=>setLimit(+e.target.value);
async function wave(){const st=await navigator.mediaDevices.getUserMedia({audio:true}),an=audio.createAnalyser();an.fftSize=128;an.smoothingTimeConstant=.85;audio.createMediaStreamSource(st).connect(an);const d=new Uint8Array(64),c=$("wave").getContext("2d");(function draw(){c.clearRect(0,0,600,140);an.getByteFrequencyData(d);for(let i=0;i<40;i++){const h=6+d[i]/255*130;c.fillStyle=`hsl(${170+i*4},85%%,68%%)`;c.fillRect(i*15,70-h/2,8,h);}requestAnimationFrame(draw);})();}
let waving=false;
async function stop(){running=false;document.body.classList.remove("live");await rec.stopListening();$("go").textContent=T.again;}
function alarm(){$("msg").textContent=T.done;boom("🔥");party("🔥");for(let i=0;i<8;i++){const o=audio.createOscillator();o.frequency.value=880;o.connect(audio.destination);o.start(audio.currentTime+i*.6);o.stop(audio.currentTime+i*.6+.35);}}
(async()=>{try{
  rec=speechCommands.create("BROWSER_FFT",undefined,URL_+"model.json",URL_+"metadata.json");
  await rec.ensureModelLoaded();
  rec.wordLabels().forEach(l=>$("cls").add(new Option(l,l)));
  const s=rec.wordLabels().find(l=>/seet|siti|sity|whist|cooker/i.test(l));
  if(s)$("cls").value=s;
  $("go").disabled=false;
}catch(e){$("msg").textContent=T.error+": "+e.message;}})();
$("go").onclick=async()=>{
  if(running)return stop();
  audio=audio||new AudioContext();audio.resume();if(!waving){waving=true;wave().catch(()=>waving=false);}ring(0);
  count=frames=noise=hits=quiet=0;last=-Infinity;ready=true;pop(0);
  try{
    await rec.listen(async r=>{
      const p=r.scores[rec.wordLabels().indexOf($("cls").value)], now=Date.now();
      $("bar").style.transform="scaleX("+p+")";
      if(frames<10){frames++;noise=Math.max(noise,p);if(frames===10){setLimit(Math.round(Math.min(.95,Math.max(.6,noise+.2))*100));$("msg").textContent=T.listen;}return;}
      if(p>=limit){quiet=0;hits++;
        if(hits>=2&&ready&&now-last>=GAP){pop(++count);ring(count/T.target*100);party();boom("💨 "+count);ready=false;last=now;if(count>=T.target){await stop();alarm();}}
      }else{hits=0;if(++quiet>=3)ready=true;}
    },{probabilityThreshold:0,overlapFactor:.5,invokeCallbackOnNoiseAndUnknown:true});
    running=true;document.body.classList.add("live");$("go").textContent=T.stop;$("msg").textContent=T.calib;
  }catch(e){$("msg").textContent=T.error+": "+e.message;}
};
""" % TM
    render(body, "@tensorflow-models/speech-commands@0.4.0/dist/speech-commands.min.js", js, T, 610)

CAMERA = """
let model, cam, current="", since=0;
async function start(lib, id){
  $("go").disabled=true;$("msg").textContent=T.loading;say(T.loading);
  try{
    model=await lib.load("%s"+id+"/model.json","%s"+id+"/metadata.json");
    cam=new lib.Webcam(320,320,true);
    await cam.setup({facingMode:T.facing});await cam.play();
    $("cam").appendChild(cam.canvas);document.body.classList.add("live");$("msg").textContent=T.ready;loop();
  }catch(e){$("msg").textContent=T.error+": "+e.message;$("go").disabled=false;}
}
""" % (TM, TM)

def umpire(T):
    body = f"""<div id="big">0/0</div><div id="cam"></div><div id="msg">{T['press']}</div><div class="meter"><div id="bar"></div></div>
<div id="pad"></div><div id="log"></div><button id="go">{T['start']}</button><button id="undo">{T['undo']}</button>"""
    js = CAMERA + """
const RULES={out:[0,1,"☝️"],six:[6,0,"🎆"],four:[4,0,"🎉"],wide:[1,0,"↔️"],noball:[1,0,"🚫"]};
let runs=0,wickets=0,past=[],ready=true;
function score(key){const [r,w,e]=RULES[key];past.push([r,w]);runs+=r;wickets+=w;pop(runs+"/"+wickets);party();boom(e+" "+T.calls[key]);chip(e+" "+T.calls[key]);$("msg").textContent=T.calls[key];say(T.calls[key]);}
for(const key in RULES){const b=document.createElement("button");b.textContent=RULES[key][2]+" "+T.calls[key];b.onclick=()=>score(key);$("pad").appendChild(b);}
async function loop(){
  cam.update();
  const {posenetOutput}=await model.estimatePose(cam.canvas);
  const b=best(await model.predict(posenetOutput));
  const key=b.probability>=.9?b.className.toLowerCase().replace(/[^a-z]/g,""):"";
  $("bar").style.transform="scaleX("+b.probability+")";
  ring(RULES[key]&&ready&&key===current?(Date.now()-since)/10:0);
  if(key!==current){current=key;since=Date.now();}
  else if(key&&Date.now()-since>=1000){
    if(!RULES[key])ready=true;
    else if(ready){ready=false;score(key);}
  }
  requestAnimationFrame(loop);
}
$("go").onclick=()=>start(tmPose,"4wHXfS-RA");
$("undo").onclick=()=>{const l=past.pop();if(l){$("log").lastChild.remove();runs-=l[0];wickets-=l[1];pop(runs+"/"+wickets);}};
"""
    render(body, "@teachablemachine/pose@0.8.6/dist/teachablemachine-pose.min.js", js, {**T, "facing": "user"}, 850)

def note(T):
    body = f"""<div id="big">₹</div><div id="cam"></div><div id="msg">{T['press']}</div><div class="meter"><div id="bar"></div></div>
<div id="log"></div><p>{T['total']}: <b id="sum">₹0</b></p><button id="go">{T['start']}</button><button id="again">{T['repeat']}</button>"""
    js = CAMERA + """
let spoken="",text="",sum=0;
async function loop(){
  cam.update();
  const b=best(await model.predict(cam.canvas));
  const v=(b.className.match(/[0-9]+/)||[""])[0];
  const key=b.probability>=.9?(T.words[v]?v:"none"):"";
  $("bar").style.transform="scaleX("+b.probability+")";
  ring(T.words[key]&&key!==spoken&&key===current?(Date.now()-since)/10:0);
  if(key!==current){current=key;since=Date.now();}
  else if(key&&key!==spoken&&Date.now()-since>=1000){
    spoken=key;
    if(key==="none"){$("msg").textContent=T.ready;}
    else{pop("₹"+key);party();boom("₹"+key);chip("₹"+key);sum+=+key;$("sum").textContent="₹"+sum;text=T.words[key]+" "+T.rupees;$("msg").textContent=text;say(text);}
  }
  requestAnimationFrame(loop);
}
$("go").onclick=()=>start(tmImage,"2X9dN2KqR");
$("again").onclick=()=>{if(text)say(text);};
"""
    render(body, "@teachablemachine/image@0.8.5/dist/teachablemachine-image.min.js", js, {**T, "facing": "environment"}, 780)
