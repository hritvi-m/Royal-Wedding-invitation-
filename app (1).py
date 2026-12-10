import base64
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Anubhav & Charu | Royal Wedding Invitation",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');
  html, body, [data-testid="stAppViewContainer"] { background:#260b13; color:#f8edda; }
  [data-testid="stHeader"], [data-testid="stToolbar"], footer { visibility:hidden; height:0; }
  .block-container { padding: .5rem .6rem 1rem !important; max-width: 100% !important; }
  h1,h2,h3,p { font-family:'Cormorant Garamond',serif; }
  .setup-note { text-align:center; color:#ddc99f; font-family:Georgia,serif; font-size:14px; margin:4px 0 10px; }
  [data-testid="stFileUploader"] { background:rgba(255,255,255,.05); border:1px solid #8e6b36; border-radius:12px; padding:8px; }
  [data-testid="stFileUploader"] label { color:#f1dfbd !important; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="setup-note">PERSONALISE YOUR INVITATION · Upload the original couple photograph below. Optional: add your own instrumental audio.</div>', unsafe_allow_html=True)
c1,c2 = st.columns(2)
with c1:
    photo = st.file_uploader("Couple photograph (required for the photo reveal)", type=["jpg","jpeg","png","webp"], key="couple_photo")
with c2:
    music = st.file_uploader("Optional instrumental music (MP3 / WAV / OGG)", type=["mp3","wav","ogg"], key="music_file")

def data_uri(upload, default=""):
    if not upload:
        return default
    raw = base64.b64encode(upload.getvalue()).decode("ascii")
    return f"data:{upload.type};base64,{raw}"

photo_uri = data_uri(photo)
music_uri = data_uri(music)

# The complete experience runs inside one responsive browser frame. All scene transitions
# and interactions are client-side, so they remain smooth without Streamlit reruns.
html = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');
:root{--wine:#3b0d1b;--wine2:#210710;--gold:#c5a15a;--gold2:#ead39b;--ivory:#f7efdf;--ink:#4a1823}
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#1c070d;color:var(--ivory);font-family:'Cormorant Garamond',serif}
#stage{position:relative;width:100%;height:min(88vh,900px);min-height:620px;overflow:hidden;background:#2a0a14;border:1px solid #9c783d;box-shadow:0 0 45px #0008}
.scene{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity:1.35s ease,visibility 1.35s;overflow:hidden}
.scene.active{opacity:1;visibility:visible}
.backdrop{position:absolute;inset:-3%;background-size:cover;background-position:center;transform:scale(1.02);transition:transform 8s ease}
.scene.active .backdrop{transform:scale(1.09)}
/* Rich architectural illustration built in CSS/SVG-like geometry, with no external image dependency. */
.palace{background:radial-gradient(ellipse at 50% 45%,#9d7042 0,#533022 35%,#1d0a10 78%),linear-gradient(90deg,#17070c,#5b2b20 50%,#17070c)}
.palace:before{content:"";position:absolute;inset:3% 7%;border:10px double #b89555;outline:2px solid #e6cc8b;outline-offset:-18px;background:repeating-linear-gradient(90deg,transparent 0 11%,#d5b46a12 11.2% 11.5%),linear-gradient(180deg,#3c1a1a99,#17090d99)}
.arch{position:absolute;left:16%;right:16%;top:7%;bottom:0;border:13px ridge #b38a48;border-bottom:0;border-radius:48% 48% 0 0/24% 24% 0 0;box-shadow:inset 0 0 0 5px #3a1a16,0 0 35px #e6ba6533}
.arch:before{content:"";position:absolute;inset:8% 8% 0;border:5px double #e4c77d;border-bottom:0;border-radius:48% 48% 0 0/24% 24% 0 0}
.pillars{position:absolute;bottom:0;left:4%;right:4%;height:86%;display:flex;justify-content:space-between;pointer-events:none}
.pillar{width:8%;height:100%;background:linear-gradient(90deg,#4a241c,#d3b477 30%,#6d4329 55%,#e2c98e 76%,#3c1b17);border:2px solid #b08a4a;box-shadow:0 0 20px #0008}
.pillar:before,.pillar:after{content:"";display:block;height:8%;margin:-2px -35%;background:linear-gradient(90deg,#492017,#e4c77e,#704027);border:2px solid #c29b58}
.pillar:after{margin-top:0}
.doorway{position:absolute;left:25%;right:25%;top:19%;bottom:0;background:radial-gradient(ellipse at 50% 40%,#ffe4a0 0,#b47c3b 24%,#35141b 70%);box-shadow:0 0 80px #f5c66c88;overflow:hidden}
.door{position:absolute;top:0;bottom:0;width:50%;background:repeating-linear-gradient(0deg,transparent 0 13%,#e4c77b30 13.2% 13.8%),linear-gradient(90deg,#260914,#722d31 35%,#3b101c 70%,#a77a3e);border:8px ridge #c5a15a;box-shadow:inset 0 0 30px #0009;transition:transform 2.7s cubic-bezier(.7,0,.2,1)}
.door:after{content:"✥  ❧  ✥";position:absolute;inset:12%;border:3px double #e6ca83;color:#e6ca83;display:grid;place-items:center;font-size:clamp(25px,5vw,60px);text-shadow:0 0 10px #f4d58a}
#doorL{left:0;transform-origin:left center}#doorR{right:0;transform-origin:right center}
#scene1.opening #doorL{transform:perspective(900px) rotateY(-104deg)}#scene1.opening #doorR{transform:perspective(900px) rotateY(104deg)}
#scene1.opening .doorway{filter:brightness(1.65)}
.goldline{position:absolute;inset:18px;border:1px solid #d7b66d;outline:1px solid #d7b66d;outline-offset:6px;pointer-events:none}
.content{position:absolute;z-index:5;left:5%;right:5%;text-align:center}
.kicker{font-size:clamp(12px,1.6vw,17px);letter-spacing:.34em;text-transform:uppercase;color:var(--gold2)}
h1,h2,.names{font-family:'Playfair Display',serif;font-weight:400}
h1{font-size:clamp(28px,5vw,58px);line-height:1.1;margin:14px 0;color:#fff1d4;text-shadow:0 3px 20px #000}
h2{font-size:clamp(25px,4vw,45px);margin:10px 0;color:#f7e7c5}
.ornament{color:var(--gold2);letter-spacing:.5em;font-size:20px;margin:12px}
button{font-family:'Cormorant Garamond',serif;cursor:pointer;color:#f9edda;background:linear-gradient(135deg,#6c2632,#310c18);border:1px solid #d2b16d;padding:13px 28px;font-size:18px;letter-spacing:.12em;box-shadow:0 7px 22px #0006;transition:transform .25s,background .25s}
button:hover{transform:translateY(-2px);background:linear-gradient(135deg,#8a3541,#42101e)}
button:disabled{opacity:.45;cursor:default}
.hint{font-size:18px;color:#f3dfb9;letter-spacing:.08em;text-shadow:0 2px 10px #000}
#scene1 .content{top:10%}#scene1 .bottom{top:auto;bottom:8%}
#scene2{background:linear-gradient(#b88b58,#4b2b24 58%,#190b10)}
.courtyard{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#fff1c2aa,transparent 38%),linear-gradient(180deg,#c89b67 0,#755039 48%,#2d1518 100%)}
.courtyard:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 12%,#f2d69a25 12.2% 12.7%),linear-gradient(90deg,#1c0b11aa,transparent 20% 80%,#1c0b11aa)}
.jharokha{position:absolute;top:10%;left:8%;right:8%;height:43%;border:8px ridge #c5a15a;border-bottom:0;border-radius:50% 50% 0 0;box-shadow:inset 0 0 40px #f9dfa033}
.fountain{position:absolute;left:50%;bottom:17%;transform:translateX(-50%);width:min(42vw,360px);height:180px;border-radius:50%;background:radial-gradient(ellipse,#b5d5d0 0 20%,#7b9b91 22% 34%,#d7c59b 36% 43%,#765039 45% 55%,#d4b579 57% 63%,#4b2b25 65%);box-shadow:0 25px 30px #14070b88}
.fountain:before{content:"";position:absolute;left:49%;bottom:75%;width:3px;height:100px;background:linear-gradient(transparent,#d7eff0,#b2d5d5,transparent);filter:drop-shadow(0 0 8px #fff)}
.floor{position:absolute;bottom:0;height:24%;width:100%;background:repeating-linear-gradient(90deg,#dfcda4 0 1px,transparent 1px 13%),repeating-linear-gradient(0deg,#dfcda4 0 1px,#b99a70 1px 52px);transform:perspective(180px) rotateX(22deg);transform-origin:bottom}
#scene2 .content{top:7%}
#scene3{background:radial-gradient(ellipse at 50% 55%,#8a5b3b,#2b1018 75%)}
.table{position:absolute;bottom:9%;left:14%;right:14%;height:23%;background:linear-gradient(#c6a36a,#5b2b26 18%,#35131b 70%);border:5px ridge #c8a45e;box-shadow:0 25px 35px #0009}
.table:before{content:"";position:absolute;left:5%;right:5%;top:-10px;height:20px;background:#e0c38a;border:2px solid #8b6339}
.envelope{position:absolute;z-index:3;left:50%;bottom:26%;transform:translateX(-50%);width:min(62vw,430px);height:245px;background:linear-gradient(135deg,#f5e8ca,#d7bd8d);border:4px double #a47b3d;box-shadow:0 15px 30px #0008;cursor:pointer;transition:transform .6s}
.envelope:before{content:"";position:absolute;inset:10px;border:1px solid #b38d4d}
.envelope .flap{position:absolute;inset:0 0 30%;background:linear-gradient(135deg,#6a1b2b,#3b0d1b);clip-path:polygon(0 0,100% 0,50% 100%);transform-origin:top;transition:transform 1.1s ease;z-index:2;border-top:4px solid #c5a15a}
.seal{position:absolute;z-index:4;left:50%;top:45%;transform:translate(-50%,-50%);width:65px;height:65px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f1d58a,#98662c 65%,#5e351d);border:3px double #f0d58f;display:grid;place-items:center;color:#531b24;font-size:27px;box-shadow:0 3px 10px #0008;transition:opacity .5s}
.envelope.open .flap{transform:rotateX(180deg);z-index:0}.envelope.open .seal{opacity:0}.envelope.open{transform:translateX(-50%) translateY(45px)}
.invite-mini{position:absolute;z-index:1;left:8%;right:8%;top:15%;height:80%;background:#f7efdf;color:#4a1823;text-align:center;padding:28px 12px;border:2px solid #c6a15c;transition:transform 1.4s .5s ease}
.envelope.open .invite-mini{transform:translateY(-155px)}
#scene3 .content{top:5%}
#scene4{background:#3a0d1b;display:flex;align-items:center;justify-content:center}
.paper{position:relative;width:min(88%,610px);height:min(76%,570px);background:repeating-linear-gradient(0deg,#f6eedf,#f6eedf 3px,#f1e5cf 4px);color:#4b1723;border:12px double #b38c4d;box-shadow:0 20px 60px #0009;padding:35px 24px;text-align:center}
.paper:before{content:"";position:absolute;inset:9px;border:1px solid #b48d4d;pointer-events:none}
.paper h2{color:#591c2a;font-size:clamp(26px,4vw,42px)}
.scratch-wrap{position:relative;width:min(100%,460px);height:170px;margin:22px auto 0;border:1px solid #b38c4d;touch-action:none}
#under{position:absolute;inset:0;background:linear-gradient(135deg,#fff5db,#e6d1a3);display:grid;place-content:center;color:#551827}
#under strong{font-family:'Playfair Display';font-size:clamp(25px,5vw,39px);letter-spacing:.08em}
#scratch{position:absolute;inset:0;width:100%;height:100%;touch-action:none}
#scene5{background:radial-gradient(ellipse at 50% 30%,#a17a52,#32111b 75%)}
.curtain-rod{position:absolute;top:10%;left:7%;right:7%;height:14px;background:linear-gradient(#f2d58e,#805a2b);z-index:4}
.curtain{position:absolute;z-index:3;top:10%;bottom:0;width:51%;background:repeating-linear-gradient(90deg,#3b0b19 0 12px,#641c2a 14px 25px,#260711 28px 38px);border:5px ridge #c3a15b;box-shadow:inset 0 0 40px #100408;transition:transform 2.7s cubic-bezier(.7,0,.2,1)}
#curtainL{left:0;transform-origin:left center}#curtainR{right:0;transform-origin:right center}
#scene5.opening #curtainL{transform:translateX(-95%) skewY(-3deg)}#scene5.opening #curtainR{transform:translateX(95%) skewY(3deg)}
.portrait{position:absolute;left:50%;top:19%;transform:translateX(-50%);height:55%;width:min(62%,460px);background:linear-gradient(135deg,#f2e5c9,#c8a978);border:8px double #d7b66d;padding:9px;box-shadow:0 15px 40px #0009;opacity:0;transition:opacity 1.5s 1.3s}
.portrait img{width:100%;height:100%;object-fit:contain;background:#f2e5c9}
#scene5.opening .portrait{opacity:1}
#scene5 .content{top:2%}.couple-caption{position:absolute;z-index:5;bottom:3%;left:0;right:0;text-align:center;opacity:0;transition:opacity 1s 2s;text-shadow:0 2px 10px #000}
#scene5.opening .couple-caption{opacity:1}
#scene6{background:radial-gradient(ellipse at 50% 45%,#6a2430,#260811 75%);display:flex;align-items:center;justify-content:center}
.final-card{width:min(90%,760px);max-height:94%;overflow:auto;padding:clamp(24px,5vw,55px);text-align:center;border:5px double #d4b36b;outline:1px solid #d4b36b;outline-offset:-14px;background:linear-gradient(135deg,#3d0d1bdf,#240710ed);box-shadow:0 0 70px #0008}
.final-card:before{content:"❧  ✥  ❧";display:block;color:#e3c77e;font-size:26px;letter-spacing:.4em}
.final-card p{font-size:clamp(17px,2.2vw,23px);line-height:1.4;color:#f0dfbd}
.final-card .names{font-size:clamp(34px,6vw,64px);line-height:1.2;color:#f6e5bf;letter-spacing:.08em}
.final-card .date{font-size:clamp(22px,3.3vw,31px);letter-spacing:.12em;color:#e4c77e}
#musicBtn{position:absolute;z-index:20;right:18px;top:18px;padding:8px 13px;font-size:15px;background:#2c0a15cc}
#progress{position:absolute;z-index:20;left:18px;top:22px;font-size:12px;letter-spacing:.2em;color:#e5cb8c}
.petals{position:absolute;inset:0;pointer-events:none;z-index:8;overflow:hidden}
.petal{position:absolute;top:-30px;width:10px;height:15px;border-radius:80% 0 80% 0;background:linear-gradient(135deg,#f6d6b3,#a52e45);opacity:.75;animation:fall linear infinite}
@keyframes fall{to{transform:translate3d(var(--drift),110vh,0) rotate(650deg)}}
@media(max-width:600px){#stage{height:82vh;min-height:600px}.content{left:7%;right:7%}.envelope{height:205px}.table{left:5%;right:5%}.paper{height:76%;padding:25px 14px}.scratch-wrap{height:155px}.portrait{width:75%;height:48%;top:25%}.couple-caption{bottom:2%}.pillars{left:1%;right:1%}.pillar{width:11%}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation-duration:.01ms!important;transition-duration:.01ms!important;scroll-behavior:auto!important}}
</style></head><body>
<div id="stage">
<div id="progress">A ROYAL CELEBRATION · 01 / 06</div><button id="musicBtn" type="button">♫ Music: Off</button>
<div class="petals" id="petals"></div>
<section class="scene active" id="scene1">
 <div class="backdrop palace"><div class="pillars"><i class="pillar"></i><i class="pillar"></i></div><div class="arch"></div><div class="doorway"><div class="door" id="doorL"></div><div class="door" id="doorR"></div></div><div class="goldline"></div></div>
 <div class="content"><div class="kicker">A royal celebration in Vrindavan</div><h1>A beautiful story<br>is about to begin...</h1><div class="ornament">✥ ❧ ✥</div></div>
 <div class="content bottom"><p class="hint">The palace awaits your arrival</p><button id="enterBtn">OPEN THE PALACE DOORS</button></div>
</section>
<section class="scene" id="scene2">
 <div class="backdrop courtyard"><div class="jharokha"></div><div class="floor"></div><div class="fountain"></div></div>
 <div class="content"><div class="kicker">A glimpse of royal serenity</div><h1>The Royal Vrindavan Courtyard</h1><p class="hint">A place where beauty, warmth and blessings meet.</p></div>
 <div class="content" style="top:auto;bottom:7%"><button id="courtyardBtn">WANDER INTO THE COURTYARD</button></div>
</section>
<section class="scene" id="scene3">
 <div class="backdrop"><div class="table"></div></div>
 <div class="content"><div class="kicker">A heartfelt invitation</div><h2>With the divine blessings of Radha Krishna...</h2><p class="hint">The Somani Family invites you to celebrate the wedding of</p><div class="ornament">ANUBHAV&nbsp; &amp; &nbsp;CHARU</div></div>
 <div class="envelope" id="envelope" role="button" tabindex="0" aria-label="Open the wedding invitation envelope">
  <div class="invite-mini"><div class="kicker" style="color:#98713b">The wedding invitation</div><h2 style="font-size:28px">ANUBHAV &amp; CHARU</h2><div class="ornament" style="color:#98713b">✥ ❧ ✥</div></div>
  <div class="flap"></div><div class="seal">❧</div>
 </div>
 <div class="content" style="top:auto;bottom:3%"><p class="hint">Tap the golden seal to open</p></div>
</section>
<section class="scene" id="scene4">
 <div class="paper"><div class="kicker" style="color:#9b753e">A little secret awaits</div><h2>Something beautiful is waiting to be revealed...</h2><div class="ornament" style="color:#a78349">✥ ❧ ✥</div>
  <div class="scratch-wrap"><div id="under"><span class="kicker" style="color:#98713b">SAVE THE DATE</span><strong>20 &amp; 21 APRIL 2027</strong><span style="letter-spacing:.25em">VRINDAVAN</span></div><canvas id="scratch"></canvas></div>
  <p style="font-size:17px;color:#76503a">Gently scratch away the golden veil to reveal the dates.</p>
 </div>
</section>
<section class="scene" id="scene5">
 <div class="backdrop"></div><div class="curtain-rod"></div>
 <div class="portrait"><img id="couplePhoto" alt="Anubhav and Charu's original couple photograph" src="__PHOTO__"></div>
 <div class="curtain" id="curtainL"></div><div class="curtain" id="curtainR"></div>
 <div class="content"><div class="kicker">A moment to treasure</div><h2>And now, introducing the two hearts behind this beautiful celebration...</h2></div>
 <div class="content" style="top:auto;bottom:9%"><button id="curtainBtn">REVEAL THE COUPLE</button></div>
 <div class="couple-caption"><h2 style="margin:0">ANUBHAV <span style="color:#e3c77e">&amp;</span> CHARU</h2><p style="font-size:20px;margin:4px">20 &amp; 21 APRIL 2027 · VRINDAVAN</p></div>
</section>
<section class="scene" id="scene6">
 <div class="final-card">
  <div class="kicker">Together with our families</div>
  <p>With the divine blessings of Radha Krishna, the Somani Family invites you to celebrate the wedding of</p>
  <div class="names">ANUBHAV<br><span style="font-size:.7em;color:#d9b96e">&amp;</span><br>CHARU</div>
  <p>Two hearts, one beautiful journey, and a lifetime of togetherness.</p>
  <div class="date">20 &amp; 21 APRIL 2027</div><h2 style="letter-spacing:.2em">VRINDAVAN</h2>
  <p>Your presence will make our celebration even more special.</p>
  <div class="ornament">❧ ✥ ❧</div><button id="replayBtn">↺ REPLAY EXPERIENCE</button>
 </div>
</section>
</div>
<audio id="music" loop src="__MUSIC__"></audio>
<script>
(()=>{
 const $=id=>document.getElementById(id), scenes=[...document.querySelectorAll('.scene')];
 let current=0,busy=false,musicOn=false,scratchDone=false,curtainDone=false,envelopeDone=false;
 const labels=['01 / 06','02 / 06','03 / 06','04 / 06','05 / 06','06 / 06'];
 function show(n){scenes[current].classList.remove('active');current=n;scenes[current].classList.add('active');$('progress').textContent='A ROYAL CELEBRATION · '+labels[n];}
 function wait(ms){return new Promise(r=>setTimeout(r,ms))}
 async function transition(n,delay=900){if(busy)return;busy=true;await wait(delay);show(n);await wait(1450);busy=false;}
 // Floating petals are lightweight DOM elements, not a video.
 for(let i=0;i<18;i++){let p=document.createElement('i');p.className='petal';p.style.left=(Math.random()*100)+'%';p.style.animationDuration=(8+Math.random()*10)+'s';p.style.animationDelay=(-Math.random()*15)+'s';p.style.setProperty('--drift',(Math.random()*150-75)+'px');$('petals').appendChild(p)}
 const audio=$('music');$('musicBtn').addEventListener('click',async()=>{if(!audio.src||audio.src.endsWith('""'))return;try{if(musicOn){audio.pause();musicOn=false;$('musicBtn').textContent='♫ Music: Off'}else{await audio.play();musicOn=true;$('musicBtn').textContent='♫ Music: On'}}catch(e){$('musicBtn').textContent='♫ Music unavailable'}});
 async function startMusic(){if(audio.getAttribute('src')&&audio.getAttribute('src')!=='__MUSIC__'){try{await audio.play();musicOn=true;$('musicBtn').textContent='♫ Music: On'}catch(e){}}}
 $('enterBtn').addEventListener('click',async()=>{if(busy)return;startMusic();busy=true;$('scene1').classList.add('opening');await wait(2700);show(1);await wait(1500);busy=false;});
 $('courtyardBtn').addEventListener('click',()=>transition(2,400));
 function openEnvelope(){if(busy||envelopeDone)return;busy=true;envelopeDone=true;$('envelope').classList.add('open');setTimeout(()=>{show(3);initScratch();busy=false},2300)}
 $('envelope').addEventListener('click',openEnvelope);$('envelope').addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();openEnvelope()}});
 function initScratch(){
  const canvas=$('scratch'),ctx=canvas.getContext('2d'),rect=canvas.getBoundingClientRect(),dpr=Math.min(devicePixelRatio||1,2);
  canvas.width=rect.width*dpr;canvas.height=rect.height*dpr;ctx.scale(dpr,dpr);
  let grad=ctx.createLinearGradient(0,0,rect.width,rect.height);grad.addColorStop(0,'#d8bd7d');grad.addColorStop(.5,'#f0dfa9');grad.addColorStop(1,'#a77b3e');ctx.fillStyle=grad;ctx.fillRect(0,0,rect.width,rect.height);
  ctx.fillStyle='#72502d';ctx.font='18px Georgia';ctx.textAlign='center';ctx.fillText('✥  SCRATCH TO REVEAL  ✥',rect.width/2,rect.height/2+6);
  ctx.globalCompositeOperation='destination-out';let drawing=false,points=0;
  function pos(e){let r=canvas.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top}}
  function scratch(e){if(!drawing||scratchDone)return;let p=pos(e);ctx.beginPath();ctx.arc(p.x,p.y,22,0,Math.PI*2);ctx.fill();points++;if(points%8===0)check()}
  function check(){let data=ctx.getImageData(0,0,canvas.width,canvas.height).data,clear=0;for(let i=3;i<data.length;i+=4)if(data[i]<40)clear++;if(clear/(data.length/4)>.43)finish()}
  function finish(){if(scratchDone)return;scratchDone=true;ctx.clearRect(0,0,canvas.width,canvas.height);setTimeout(()=>transition(4,700),900)}
  canvas.addEventListener('pointerdown',e=>{drawing=true;canvas.setPointerCapture(e.pointerId);scratch(e)});canvas.addEventListener('pointermove',scratch);['pointerup','pointercancel','lostpointercapture'].forEach(ev=>canvas.addEventListener(ev,()=>drawing=false));
 }
 $('curtainBtn').addEventListener('click',async()=>{if(busy||curtainDone)return;busy=true;curtainDone=true;$('scene5').classList.add('opening');await wait(3000);busy=false;setTimeout(()=>transition(5,1800),1300)});
 $('replayBtn').addEventListener('click',()=>{if(busy)return;busy=true;audio.pause();musicOn=false;$('musicBtn').textContent='♫ Music: Off';$('scene1').classList.remove('opening');$('envelope').classList.remove('open');$('scene5').classList.remove('opening');envelopeDone=false;scratchDone=false;curtainDone=false;show(0);$('progress').textContent='A ROYAL CELEBRATION · 01 / 06';busy=false;});
 // Keep a helpful fallback if no photo was uploaded yet.
 const photo=$('couplePhoto');if(!photo.getAttribute('src')||photo.getAttribute('src')==='__PHOTO__'){photo.style.display='none';const msg=document.createElement('div');msg.style.cssText='height:100%;display:grid;place-items:center;color:#5a2630;text-align:center;font-size:20px;padding:18px';msg.textContent='Upload the original couple photograph above to personalise this reveal.';photo.parentElement.appendChild(msg)}
})();
</script></body></html>"""

html = html.replace("__PHOTO__", photo_uri if photo_uri else "")
html = html.replace("__MUSIC__", music_uri if music_uri else "")
components.html(html, height=720, scrolling=False)
