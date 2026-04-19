import streamlit as st
import time
import random

st.set_page_config(
    page_title="Monkey Banana | Pixel Quest",
    page_icon="🍌",
    layout="wide",
)

# ── GLOBAL CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');

:root {
    --px-bg:      #0a0a0f;
    --px-panel:   #12121f;
    --px-border:  #2a2a4a;
    --px-green:   #39ff14;
    --px-yellow:  #ffe600;
    --px-orange:  #ff6a00;
    --px-pink:    #ff2d78;
    --px-blue:    #00d4ff;
    --px-purple:  #b44bff;
    --px-red:     #ff3333;
    --px-dim:     #555577;
}

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: var(--px-bg) !important;
    color: var(--px-green) !important;
    font-family: 'VT323', monospace !important;
}
[data-testid="stAppViewContainer"] > .main { background: transparent !important; }
[data-testid="stHeader"]  { background: transparent !important; }
[data-testid="stSidebar"] {
    background: #0d0d18 !important;
    border-right: 2px solid var(--px-border) !important;
}

/* scanline overlay */
body::after {
    content:'';
    position:fixed; inset:0;
    background: repeating-linear-gradient(
        0deg,
        transparent 0px,
        transparent 3px,
        rgba(0,0,0,.18) 3px,
        rgba(0,0,0,.18) 4px
    );
    pointer-events: none;
    z-index: 9999;
}

/* ── HEADER ── */
.header-wrap {
    border: 3px solid var(--px-green);
    border-radius: 0;
    padding: 14px 24px 10px;
    margin-bottom: 14px;
    position: relative;
    background: #0d0d18;
    box-shadow: 0 0 30px var(--px-green)44, inset 0 0 20px #00000044;
}
.header-wrap::before {
    content: '▶ MONKEY BANANA QUEST ◀';
    font-family: 'Press Start 2P', monospace;
    font-size: .75rem;
    color: var(--px-yellow);
    letter-spacing: 3px;
    display: block;
    text-align: center;
    text-shadow: 0 0 10px var(--px-yellow);
}
.header-sub {
    text-align:center;
    color: var(--px-dim);
    font-size: 1.2rem;
    margin-top: 4px;
    font-family: 'VT323', monospace;
    letter-spacing: 2px;
}
.insert-coin {
    text-align:center;
    font-family:'Press Start 2P',monospace;
    font-size:.55rem;
    color:var(--px-pink);
    animation: blink 1s step-end infinite;
    margin-top:6px;
    letter-spacing:2px;
}
@keyframes blink { 50%{opacity:0} }

/* ── GAME SCREEN ── */
.game-screen {
    background: #000;
    border: 4px solid var(--px-green);
    box-shadow: 0 0 0 2px #000, 0 0 0 4px var(--px-green)88,
                0 0 40px var(--px-green)33;
    position: relative;
    overflow: hidden;
    height: 360px;
    image-rendering: pixelated;
}

/* CRT corner decorations */
.game-screen::before {
    content:'';
    position:absolute; inset:0;
    background: radial-gradient(ellipse at center,
        transparent 60%, rgba(0,0,0,.7) 100%);
    pointer-events:none; z-index:20;
}

/* SKY gradient */
.sky {
    position:absolute; inset:0;
    background: linear-gradient(180deg, #050510 0%, #0a0a2a 55%, #0d1a0d 55%, #071207 100%);
}

/* PIXEL GRID floor */
.floor-px {
    position:absolute; bottom:0; left:0; right:0; height:72px;
    background:
        repeating-linear-gradient(90deg, #1a3a0a 0px, #1a3a0a 15px, #153008 15px, #153008 16px),
        linear-gradient(180deg, #1d4010 0%, #0d2008 100%);
    border-top: 4px solid #4aaa20;
}

/* PIXEL CLOUDS */
.cloud {
    position:absolute;
    font-size:1.8rem;
    opacity:.4;
    animation: drift linear infinite;
    filter: blur(1px) brightness(0.5) sepia(1) hue-rotate(90deg);
}
@keyframes drift { from{transform:translateX(0)} to{transform:translateX(20px)} }

/* POSITION MARKERS */
.px-marker {
    position:absolute;
    bottom: 72px;
    width:3px; height:220px;
    background: repeating-linear-gradient(180deg, var(--px-dim) 0px, var(--px-dim) 4px, transparent 4px, transparent 8px);
    opacity:.4;
}
.px-label {
    position:absolute;
    bottom: 58px;
    font-family:'Press Start 2P',monospace;
    font-size:.55rem;
    color: var(--px-yellow);
    text-shadow: 0 0 8px var(--px-yellow);
}

/* ROPE (pixel style) */
.rope-px {
    position:absolute; top:0;
    width:4px;
    background: repeating-linear-gradient(
        180deg,
        #8B6914 0px, #C8930A 4px, #8B6914 8px
    );
    transition: height .6s steps(8);
}

/* BANANA pixel */
.banana-px {
    position:absolute;
    font-size:2.6rem;
    top:14px;
    transition: left .5s steps(6);
    image-rendering:pixelated;
    filter: drop-shadow(0 0 8px #ffe60088);
    animation: px-sway 2s steps(4) infinite;
    z-index:5;
}
.banana-px.grabbed {
    animation: px-float 0.4s steps(4) infinite alternate;
    filter: drop-shadow(0 0 16px #ffe600cc);
}
@keyframes px-sway  { 0%,100%{transform:rotate(-8deg)} 50%{transform:rotate(8deg)} }
@keyframes px-float { from{transform:translateY(0)} to{transform:translateY(-6px)} }

/* BOX pixel */
.box-px {
    position:absolute;
    bottom: 72px;
    font-size:2.2rem;
    transition: left .7s steps(10);
    image-rendering:pixelated;
    filter: drop-shadow(2px 4px 0 #00000088);
    z-index:6;
}

/* MONKEY pixel */
.monkey-px {
    position:absolute;
    bottom: 72px;
    font-size:2.6rem;
    transition: left .7s steps(10), bottom .4s steps(5);
    image-rendering:pixelated;
    filter: drop-shadow(2px 4px 0 #00000088);
    z-index:10;
}
.monkey-px.on-box  { bottom: 118px; }
.monkey-px.win     { animation: px-win .35s steps(3) infinite alternate; }
@keyframes px-win  { from{transform:scaleX(1) translateY(0)} to{transform:scaleX(-1) translateY(-8px)} }

/* HP / SCORE bar */
.hud {
    position:absolute; top:8px; left:10px; right:10px;
    display:flex; justify-content:space-between; align-items:center;
    z-index:15;
}
.hud-left, .hud-right {
    font-family:'Press Start 2P',monospace;
    font-size:.45rem;
    color: var(--px-green);
    text-shadow: 0 0 6px var(--px-green);
}
.hearts { color: var(--px-red); letter-spacing:2px; }
.score-val { color: var(--px-yellow); }
.step-indicator {
    font-family:'Press Start 2P',monospace;
    font-size:.42rem;
    color:var(--px-blue);
    text-align:center;
}

/* ── TERMINAL LOG ── */
.terminal {
    background: #000;
    border: 3px solid var(--px-green);
    box-shadow: 0 0 20px var(--px-green)22;
    height:360px; overflow-y:auto;
    padding:12px 14px;
    font-family:'VT323',monospace;
    font-size:1.1rem;
}
.terminal::-webkit-scrollbar { width:6px; }
.terminal::-webkit-scrollbar-track { background:#000; }
.terminal::-webkit-scrollbar-thumb { background:var(--px-green); }
.t-header {
    font-family:'Press Start 2P',monospace;
    font-size:.5rem;
    color:var(--px-green);
    border-bottom:1px solid var(--px-green)44;
    padding-bottom:8px; margin-bottom:8px;
    letter-spacing:2px;
}
.t-line { margin:3px 0; line-height:1.5; }
.t-walk  { color:var(--px-blue); }
.t-push  { color:var(--px-yellow); }
.t-climb { color:var(--px-orange); }
.t-grasp { color:var(--px-pink); }
.t-goal  { color:var(--px-green); font-family:'Press Start 2P',monospace; font-size:.55rem; animation:blink .5s step-end infinite; }
.t-sys   { color:var(--px-dim); }
.prompt  { color:var(--px-purple); }

/* ── STAT GRID ── */
.stat-grid {
    display:grid; grid-template-columns:1fr 1fr;
    gap:8px; margin:10px 0;
}
.stat-box {
    background:#0d0d18;
    border:2px solid var(--px-border);
    padding:8px 12px;
    font-family:'Press Start 2P',monospace;
    font-size:.42rem;
    color:var(--px-dim);
}
.stat-box .s-label { margin-bottom:4px; letter-spacing:1px; }
.stat-box .s-val { color:var(--px-yellow); font-size:.6rem; }
.stat-box.active { border-color:var(--px-green); color:var(--px-green); }
.stat-box.active .s-val { color:var(--px-green); text-shadow:0 0 8px var(--px-green); }

/* ── STEP LIST ── */
.px-step {
    border:2px solid var(--px-border);
    padding:8px 12px;
    margin:6px 0;
    font-family:'Press Start 2P',monospace;
    font-size:.42rem;
    color:var(--px-dim);
    display:flex; align-items:center; gap:10px;
    letter-spacing:1px;
    position:relative;
    overflow:hidden;
}
.px-step::before {
    content:'';
    position:absolute; left:0; top:0; bottom:0; width:3px;
    background:var(--px-border);
}
.px-step.done  { color:var(--px-green); border-color:var(--px-green)66; }
.px-step.done::before  { background:var(--px-green); }
.px-step.active{ color:var(--px-yellow); border-color:var(--px-yellow); animation:border-pulse 1s ease infinite; }
.px-step.active::before{ background:var(--px-yellow); box-shadow:0 0 10px var(--px-yellow); }
@keyframes border-pulse { 0%,100%{box-shadow:none} 50%{box-shadow:0 0 12px var(--px-yellow)66} }

/* ── BUTTONS ── */
div[data-testid="stButton"] button {
    font-family:'Press Start 2P',monospace !important;
    font-size:.55rem !important;
    border-radius:0 !important;
    padding:12px 20px !important;
    border:3px solid currentColor !important;
    letter-spacing:1px !important;
    text-transform:uppercase !important;
    transition:all .1s !important;
    cursor:pointer !important;
}
div[data-testid="stButton"] button:hover {
    transform:translate(-2px,-2px) !important;
    box-shadow: 4px 4px 0 currentColor !important;
}
div[data-testid="stButton"] button:active {
    transform:translate(2px,2px) !important;
    box-shadow: none !important;
}

/* ── PROGRESS BAR ── */
.px-progress-wrap {
    border:2px solid var(--px-green)66;
    padding:4px;
    margin:8px 0;
}
.px-progress-inner {
    height:16px;
    background: repeating-linear-gradient(
        90deg, var(--px-green) 0px, var(--px-green) 12px,
        #003300 12px, #003300 16px
    );
    transition:width .5s steps(8);
    box-shadow: 0 0 10px var(--px-green)88;
}
.px-progress-label {
    font-family:'Press Start 2P',monospace;
    font-size:.42rem;
    color:var(--px-green);
    text-align:right;
    margin-top:4px;
}

/* ── VICTORY ── */
.victory {
    border:4px solid var(--px-yellow);
    padding:20px;
    text-align:center;
    margin-top:12px;
    background:#0a0800;
    box-shadow:0 0 40px var(--px-yellow)44;
    animation:fadeIn .4s steps(4);
}
.victory-title {
    font-family:'Press Start 2P',monospace;
    font-size:1rem;
    color:var(--px-yellow);
    text-shadow:0 0 20px var(--px-yellow);
    animation:blink .6s step-end infinite;
    letter-spacing:4px;
}
.victory-sub {
    font-size:1.4rem;
    color:var(--px-green);
    margin-top:8px;
    letter-spacing:2px;
}
@keyframes fadeIn { from{opacity:0} to{opacity:1} }

div[data-testid="stColumn"] { padding: 4px 8px !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
def reset():
    st.session_state.monkey_pos = "A"
    st.session_state.box_pos    = "C"
    st.session_state.banana_pos = "B"
    st.session_state.on_box     = False
    st.session_state.has_banana = False
    st.session_state.step       = 0
    st.session_state.logs       = []
    st.session_state.solved     = False
    st.session_state.score      = 0

if "step" not in st.session_state:
    reset()

# Position → CSS left
POS = {"A": "8%", "B": "44%", "C": "72%"}
ROPE= {"A":"10%","B":"46%","C":"74%"}
SCORE_MAP = {1:100, 2:250, 3:450, 4:1000}

def add_log(msg, kind="sys"):
    st.session_state.logs.append((msg, kind))

def next_step():
    s = st.session_state
    if s.step == 0:
        add_log(f"> WALK :: {s.monkey_pos} → {s.box_pos}", "walk")
        s.monkey_pos = s.box_pos
        s.score += 100
    elif s.step == 1:
        add_log(f"> PUSH_BOX :: {s.box_pos} → {s.banana_pos}", "push")
        s.box_pos = s.banana_pos
        s.monkey_pos = s.banana_pos
        s.score += 150
    elif s.step == 2:
        add_log(f"> CLIMB :: monkey ascends box at {s.box_pos}", "climb")
        s.on_box = True
        s.score += 200
    elif s.step == 3:
        add_log(f"> GRASP :: banana acquired! 🍌", "grasp")
        s.has_banana = True
        s.solved = True
        s.score += 550
        add_log("*** GOAL STATE REACHED ***", "goal")
    s.step += 1

# ── Render scene ───────────────────────────────────────────────────────────────
def render_scene():
    s = st.session_state
    mk = POS[s.monkey_pos]
    bx = POS[s.box_pos]
    ba = POS[s.banana_pos]
    rp = ROPE[s.banana_pos]

    mk_cls = ""
    if s.on_box:   mk_cls += " on-box"
    if s.solved:   mk_cls += " win"

    hearts = "♥ ♥ ♥" if s.step < 3 else ("♥ ♥ ♥" if s.step < 4 else "♥ ♥ ♥")
    prog   = min(s.step * 25, 100)
    step_names = ["WALK","PUSH","CLIMB","GRASP","DONE"]
    cur_action = step_names[min(s.step, 4)]

    # pixel trees
    trees = ''.join([
        f'<div style="position:absolute;bottom:72px;left:{p}%;font-size:2.4rem;opacity:.6">🌲</div>'
        for p in [3, 92]
    ])

    html = f"""
    <div class="game-screen">
      <div class="sky"></div>

      <!-- HUD -->
      <div class="hud">
        <div class="hud-left">
          <div>SCORE</div>
          <div class="score-val">{str(s.score).zfill(6)}</div>
        </div>
        <div class="step-indicator">
          STEP {s.step}/4<br>
          [{cur_action}]
        </div>
        <div class="hud-right">
          <div>LIFE</div>
          <div class="hearts">{hearts}</div>
        </div>
      </div>

      <!-- clouds -->
      <div class="cloud" style="left:15%;top:12%;animation-duration:8s">☁</div>
      <div class="cloud" style="left:55%;top:8%;animation-duration:11s">☁</div>
      <div class="cloud" style="left:78%;top:14%;animation-duration:6s">☁</div>

      <!-- position markers -->
      <div class="px-marker" style="left:10%"></div>
      <div class="px-marker" style="left:46%"></div>
      <div class="px-marker" style="left:74%"></div>
      <div class="px-label" style="left:8.5%">A</div>
      <div class="px-label" style="left:44.5%">B</div>
      <div class="px-label" style="left:72.5%">C</div>

      <!-- rope + banana -->
      <div class="rope-px" style="left:{rp};height:80px;"></div>
      <div class="banana-px {'grabbed' if s.has_banana else ''}" style="left:{ba}">
        {'✨' if s.has_banana else '🍌'}
      </div>

      <!-- trees -->
      {trees}

      <!-- box -->
      <div class="box-px" style="left:{bx}">📦</div>

      <!-- monkey -->
      <div class="monkey-px{mk_cls}" style="left:{mk}">🐒</div>

      <!-- floor -->
      <div class="floor-px"></div>
    </div>

    <!-- progress bar below screen -->
    <div class="px-progress-wrap">
      <div class="px-progress-inner" style="width:{prog}%"></div>
    </div>
    <div class="px-progress-label">PROGRESS: {prog}%</div>
    """
    return html

# ── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='font-family:"Press Start 2P",monospace;font-size:.6rem;
         color:var(--px-green);text-shadow:0 0 8px var(--px-green);
         text-align:center;padding:14px 0 10px;letter-spacing:2px;
         border-bottom:2px solid #1a1a3a;margin-bottom:12px'>
      ◈ QUEST LOG ◈
    </div>
    """, unsafe_allow_html=True)

    steps_data = [
        ("01","WALK TO BOX",   "Find the wooden crate"),
        ("02","PUSH THE BOX",  "Move it under the fruit"),
        ("03","CLIMB UP",      "Scale to new heights"),
        ("04","GRAB BANANA",   "Seize the golden prize"),
    ]
    cur = st.session_state.step
    for i,(num,title,desc) in enumerate(steps_data):
        cls = "done" if cur>i else ("active" if cur==i else "")
        icon = "✓" if cur>i else ("►" if cur==i else "·")
        st.markdown(f"""
        <div class="px-step {cls}">
          <span style='font-size:1.2rem'>{icon}</span>
          <div>
            <div style='font-size:.38rem;color:#555577'>STAGE {num}</div>
            <div>{title}</div>
            <div style='font-family:VT323,monospace;font-size:.95rem;color:#888;margin-top:2px'>{desc}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='font-family:"Press Start 2P",monospace;font-size:.5rem;
         color:var(--px-purple);letter-spacing:2px;margin-bottom:8px'>
      ◈ WORLD MAP ◈
    </div>
    <div style='font-family:VT323,monospace;font-size:1rem;color:#555577;
         border:2px solid #1a1a3a;padding:10px;line-height:1.6'>
      [ A ]---[ B ]---[ C ]<br>
      MONKEY  BANANA   BOX<br>
      START   TARGET  INIT
    </div>
    """, unsafe_allow_html=True)

# ── MAIN ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-wrap">
  <div class="header-sub">— A CLASSIC AI PLANNING PUZZLE —</div>
  <div class="insert-coin">INSERT COIN TO CONTINUE</div>
</div>
""", unsafe_allow_html=True)

# Stat grid
s = st.session_state
st.markdown(f"""
<div class="stat-grid">
  <div class="stat-box {'active' if True else ''}">
    <div class="s-label">🐒 MONKEY POS</div>
    <div class="s-val">ZONE [ {s.monkey_pos} ]</div>
  </div>
  <div class="stat-box">
    <div class="s-label">📦 BOX POS</div>
    <div class="s-val">ZONE [ {s.box_pos} ]</div>
  </div>
  <div class="stat-box">
    <div class="s-label">🍌 BANANA POS</div>
    <div class="s-val">ZONE [ {s.banana_pos} ]</div>
  </div>
  <div class="stat-box {'active' if s.solved else ''}">
    <div class="s-label">🏆 STATUS</div>
    <div class="s-val">{'COMPLETE!' if s.solved else 'IN PROGRESS'}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Scene + Terminal
col1, col2 = st.columns([3, 2])

with col1:
    st.markdown(render_scene(), unsafe_allow_html=True)

with col2:
    log_html = '<div class="terminal"><div class="t-header">◈ SYS TERMINAL v1.0 ◈</div>'
    if not s.logs:
        log_html += '<div class="t-line t-sys"><span class="prompt">>_</span> AWAITING INPUT...</div>'
        log_html += '<div class="t-line t-sys"><span class="prompt">>_</span> MONKEY STANDING BY</div>'
        log_html += '<div class="t-line t-sys"><span class="prompt">>_</span> PRESS [NEXT] TO EXEC</div>'
    for msg, kind in s.logs:
        prefix = {"walk":"[MOVE]","push":"[PUSH]","climb":"[CLMB]","grasp":"[GRAB]","goal":"[GOAL]","sys":"[SYS ]"}.get(kind,"[LOG ]")
        log_html += f'<div class="t-line t-{kind}"><span class="prompt">{prefix}</span> {msg}</div>'
    log_html += '</div>'
    st.markdown(log_html, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Buttons
b1, b2, b3, b4 = st.columns([1.2, 1.5, 1.2, 3])

with b1:
    disabled = st.session_state.step >= 4
    if st.button("► NEXT", disabled=disabled, use_container_width=True):
        next_step()
        st.rerun()

with b2:
    if st.button("⚡ AUTO RUN", disabled=disabled, use_container_width=True):
        while st.session_state.step < 4:
            next_step()
            time.sleep(0.05)
        st.rerun()

with b3:
    if st.button("↺ RESET", use_container_width=True):
        reset()
        st.rerun()

# Victory screen
if st.session_state.solved:
    st.markdown(f"""
    <div class="victory">
      <div class="victory-title">★  YOU WIN!  ★</div>
      <div class="victory-sub">GOAL STATE ACHIEVED IN 4 STEPS</div>
      <div style='margin-top:12px;font-family:"Press Start 2P",monospace;
           font-size:.55rem;color:#ffe600;letter-spacing:3px'>
        FINAL SCORE: {st.session_state.score:06d} PTS
      </div>
      <div style='margin-top:8px;font-family:VT323,monospace;
           font-size:1.1rem;color:#39ff14'>
        MONKEY HAS OBTAINED THE BANANA 🍌<br>
        PLANNING ALGORITHM: SUCCESS ✓
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.balloons()