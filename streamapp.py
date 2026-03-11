import streamlit as st
import requests
import uuid
import re

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Lumen",
    page_icon="◎",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@300;400;500&display=swap');

:root {
  --cream:       #faf8f4;
  --paper:       #ffffff;
  --ink:         #1c1917;
  --ink-soft:    #78716c;
  --ink-faint:   #c7c3bc;
  --sage:        #7c9e8f;
  --sage-glow:   rgba(124,158,143,0.18);
  --sage-light:  #f0f5f3;
  --warm-line:   #e8e3da;
  --user-bg:     #1c1917;
  --user-text:   #faf8f4;
  --radius-lg:   20px;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [class*="css"], .main, .stApp {
  font-family: 'Geist', sans-serif !important;
  background: var(--cream) !important;
  color: var(--ink) !important;
}

#MainMenu, footer, header,
[data-testid="collapsedControl"],
[data-testid="stSidebarNav"] { display: none !important; }

[data-testid="stSidebar"] { display: none !important; }

.block-container {
  max-width: 660px !important;
  padding: 0 24px 160px !important;
  margin: 0 auto !important;
}

/* ── NAV ── */
.nav {
  position: fixed;
  top: 0; left: 0; right: 0;
  height: 54px;
  background: rgba(250,248,244,0.94);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--warm-line);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 28px;
  z-index: 1000;
}
.nav-logo {
  font-family: 'Instrument Serif', serif;
  font-size: 21px;
  color: var(--ink);
  display: flex;
  align-items: center;
  gap: 7px;
}
.nav-logo .ring {
  width: 20px; height: 20px;
  border-radius: 50%;
  border: 1.5px solid var(--sage);
  display: flex; align-items: center; justify-content: center;
  font-size: 8px;
  color: var(--sage);
}
.nav-chat-title {
  font-size: 12px;
  color: var(--ink-soft);
  max-width: 200px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.nav-spacer { height: 70px; }

/* ── SESSION CHIPS ── */
.chip-row {
  display: flex;
  gap: 7px;
  overflow-x: auto;
  padding: 14px 0 10px;
  scrollbar-width: none;
}
.chip-row::-webkit-scrollbar { display: none; }

/* Override Streamlit button styles for chips */
div[data-testid="stHorizontalBlock"] .stButton > button {
  background: var(--paper) !important;
  border: 1px solid var(--warm-line) !important;
  border-radius: 100px !important;
  color: var(--ink-soft) !important;
  font-family: 'Geist', sans-serif !important;
  font-size: 12px !important;
  font-weight: 400 !important;
  padding: 4px 13px !important;
  height: auto !important;
  min-height: unset !important;
  white-space: nowrap !important;
  box-shadow: none !important;
  transition: all 0.15s !important;
  line-height: 1.6 !important;
}
div[data-testid="stHorizontalBlock"] .stButton > button:hover {
  border-color: var(--sage) !important;
  color: var(--sage) !important;
  background: var(--sage-light) !important;
}

/* ── DIVIDER ── */
.hr { height: 1px; background: var(--warm-line); margin: 2px 0 26px; }

/* ── EMPTY STATE ── */
.empty-wrap {
  padding: 72px 0 40px;
  text-align: center;
}
.empty-glyph {
  font-family: 'Instrument Serif', serif;
  font-size: 48px;
  color: var(--ink-faint);
  display: block;
  margin-bottom: 16px;
  line-height: 1;
}
.empty-head {
  font-family: 'Instrument Serif', serif;
  font-size: 28px;
  color: var(--ink);
  margin-bottom: 8px;
}
.empty-sub {
  font-size: 13.5px;
  color: var(--ink-soft);
}

/* ── MESSAGES ── */
.msg-block { margin-bottom: 24px; animation: rise 0.22s ease both; }
@keyframes rise {
  from { opacity: 0; transform: translateY(6px); }
  to   { opacity: 1; transform: translateY(0); }
}

.msg-user {
  display: flex;
  justify-content: flex-end;
}
.bubble-user {
  background: var(--user-bg);
  color: var(--user-text);
  padding: 11px 16px;
  border-radius: var(--radius-lg) var(--radius-lg) 4px var(--radius-lg);
  font-size: 14px;
  line-height: 1.65;
  max-width: 80%;
  word-break: break-word;
  box-shadow: 0 2px 10px rgba(28,25,23,0.14);
}

.msg-ai { display: flex; flex-direction: column; gap: 5px; }
.ai-tag {
  font-size: 10px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--sage);
  padding-left: 2px;
  font-weight: 500;
}
.bubble-ai {
  background: var(--paper);
  color: var(--ink);
  padding: 14px 18px;
  border-radius: 4px var(--radius-lg) var(--radius-lg) var(--radius-lg);
  font-size: 14px;
  line-height: 1.75;
  border: 1px solid var(--warm-line);
  box-shadow: 0 1px 4px rgba(0,0,0,0.04);
  transition: box-shadow 0.2s;
  word-break: break-word;
}
.bubble-ai:hover { box-shadow: 0 4px 18px var(--sage-glow); }

/* ── THINKING ── */
.thinking-block { display: flex; flex-direction: column; gap: 5px; margin-bottom: 20px; }
.thinking-dots {
  display: flex; gap: 5px;
  padding: 13px 17px;
  background: var(--paper);
  border: 1px solid var(--warm-line);
  border-radius: 4px var(--radius-lg) var(--radius-lg) var(--radius-lg);
  width: fit-content;
}
.thinking-dots span {
  width: 5px; height: 5px;
  border-radius: 50%;
  background: var(--ink-faint);
  animation: blink 1.3s ease-in-out infinite;
}
.thinking-dots span:nth-child(2) { animation-delay: 0.18s; }
.thinking-dots span:nth-child(3) { animation-delay: 0.36s; }
@keyframes blink {
  0%,80%,100% { opacity:0.2; transform:scale(0.8); }
  40%          { opacity:1;   transform:scale(1);   }
}

/* ── INPUT BAR ── */
.input-float {
  position: fixed;
  bottom: 0; left: 0; right: 0;
  padding: 10px 0 22px;
  background: linear-gradient(to top, var(--cream) 68%, transparent);
  z-index: 999;
  display: flex;
  justify-content: center;
}

/* pill wrapper — faked with column styling */
div[data-testid="stHorizontalBlock"].input-row {
  background: var(--paper);
  border: 1px solid var(--warm-line);
  border-radius: 100px;
  padding: 5px 5px 5px 20px;
  max-width: 612px;
  margin: 0 24px;
  box-shadow: 0 2px 14px rgba(0,0,0,0.055);
  transition: border-color 0.2s, box-shadow 0.2s;
}
div[data-testid="stHorizontalBlock"].input-row:focus-within {
  border-color: var(--sage);
  box-shadow: 0 2px 20px var(--sage-glow);
}

/* text input inside pill */
div[data-testid="stTextInput"] label { display: none !important; }
div[data-testid="stTextInput"] > div,
div[data-testid="stTextInput"] > div > div {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  padding: 0 !important;
}
div[data-testid="stTextInput"] input {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  font-family: 'Geist', sans-serif !important;
  font-size: 14px !important;
  color: var(--ink) !important;
  padding: 8px 0 !important;
  caret-color: var(--sage) !important;
}
div[data-testid="stTextInput"] input::placeholder { color: var(--ink-faint) !important; }

/* send button */
.send-col .stButton > button {
  width: 36px !important; height: 36px !important;
  min-height: 36px !important;
  border-radius: 50% !important;
  background: var(--ink) !important;
  color: var(--cream) !important;
  border: none !important;
  font-size: 15px !important;
  padding: 0 !important;
  box-shadow: none !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  transition: background 0.15s, transform 0.1s !important;
}
.send-col .stButton > button:hover {
  background: var(--sage) !important;
  transform: scale(1.06) !important;
}

/* char counter */
.char-note { font-size: 11px; color: var(--ink-faint); text-align: right; margin-top: 2px; }
.char-note.warn { color: #c0392b; }

[data-testid="column"] { padding: 0 2px !important; }
div[data-testid="stHorizontalBlock"] { align-items: center !important; gap: 0 !important; }
[data-testid="stSpinner"] { display: none !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def make_name(messages):
    for m in messages:
        if m["role"] == "user":
            txt = re.sub(r'\s+', ' ', m["content"].strip())
            return (txt[:26] + "…") if len(txt) > 26 else txt
    return "New chat"


def call_api(prompt):
    try:
        r = requests.post("http://127.0.0.1:8000/chat", json={"prompt": prompt}, timeout=30)
        if r.status_code == 200:
            return r.json().get("reply", "No reply.")
        return f"⚠ Server error ({r.status_code})."
    except requests.exceptions.ConnectionError:
        return "⚠ Backend not reachable. Start FastAPI on port 8000."
    except Exception as e:
        return f"⚠ {e}"


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "convos" not in st.session_state:
    st.session_state.convos = {}
if "names" not in st.session_state:
    st.session_state.names = {}
if "order" not in st.session_state:
    st.session_state.order = []
if "active" not in st.session_state:
    cid = str(uuid.uuid4())
    st.session_state.convos[cid] = []
    st.session_state.names[cid]  = "New chat"
    st.session_state.order.append(cid)
    st.session_state.active = cid


def new_chat():
    cid = str(uuid.uuid4())
    st.session_state.convos[cid] = []
    st.session_state.names[cid]  = "New chat"
    st.session_state.order.insert(0, cid)
    st.session_state.active = cid


# ─────────────────────────────────────────────
# REFS
# ─────────────────────────────────────────────
active_id   = st.session_state.active
active_name = st.session_state.names.get(active_id, "New chat")
msgs        = st.session_state.convos[active_id]

# ─────────────────────────────────────────────
# FIXED NAV
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="nav">
  <div class="nav-logo"><div class="ring">◎</div>Lumen</div>
  <div class="nav-chat-title">{active_name}</div>
</div>
<div class="nav-spacer"></div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SESSION CHIP ROW  (＋ New  |  chat1  chat2 …)
# ─────────────────────────────────────────────
recent = st.session_state.order[:7]
cols = st.columns([1.2] + [2] * len(recent))

with cols[0]:
    if st.button("＋ New", key="new_btn"):
        new_chat()
        st.rerun()

for i, cid in enumerate(recent):
    name = st.session_state.names.get(cid, "Chat")
    label = ("▸ " if cid == active_id else "") + name
    with cols[i + 1]:
        if st.button(label, key=f"chip_{cid}"):
            st.session_state.active = cid
            st.rerun()

st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# MESSAGES
# ─────────────────────────────────────────────
if not msgs:
    st.markdown("""
    <div class="empty-wrap">
      <span class="empty-glyph">◎</span>
      <div class="empty-head">What's on your mind?</div>
      <div class="empty-sub">Ask anything. Think together.</div>
    </div>
    """, unsafe_allow_html=True)
else:
    for m in msgs:
        if m["role"] == "user":
            st.markdown(f"""
            <div class="msg-block msg-user">
              <div class="bubble-user">{m["content"]}</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="msg-block msg-ai">
              <span class="ai-tag">Lumen</span>
              <div class="bubble-ai">{m["content"]}</div>
            </div>""", unsafe_allow_html=True)

st.markdown("<div style='height:90px'></div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# INPUT
# ─────────────────────────────────────────────
c1, c2 = st.columns([11, 1])
with c1:
    prompt = st.text_input("m", placeholder="Ask anything…",
                           label_visibility="collapsed", key="input_box")
with c2:
    send = st.button("↑", key="send_btn")

if prompt:
    n = len(prompt)
    cls = "warn" if n > 460 else ""
    st.markdown(f'<div class="char-note {cls}">{n} / 500</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HANDLE SEND
# ─────────────────────────────────────────────
if send and prompt:
    if len(prompt) > 500:
        st.warning("Keep it under 500 characters.")
    else:
        msgs.append({"role": "user", "content": prompt})
        if len(msgs) == 1:
            st.session_state.names[active_id] = make_name(msgs)

        st.markdown("""
        <div class="thinking-block">
          <span class="ai-tag">Lumen</span>
          <div class="thinking-dots"><span></span><span></span><span></span></div>
        </div>""", unsafe_allow_html=True)

        reply = call_api(prompt)
        msgs.append({"role": "ai", "content": reply})
        st.rerun()