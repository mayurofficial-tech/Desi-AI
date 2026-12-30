import streamlit as st
import widgets

st.set_page_config(page_title="Desi AI", page_icon="✨", layout="wide")

TEXT = {
"हिन्दी": dict(
 home="🏠 होम", seeti="🍲 सीटी गिनने वाला", umpire="🏏 AI अंपायर", note="💵 नोट दोस्त",
 title="देसी AI", tag="घर के काम आने वाले तीन स्मार्ट साथी", open="खोलें", back="← होम", choose="प्रोजेक्ट चुनें",
 info=dict(seeti="कुकर की सीटी गिनकर गैस बंद करने की याद दिलाता है।", umpire="अंपायर के इशारे देखकर स्कोर लिखता है।", note="नोट देखकर उसकी क़ीमत बोलता है।"),
 help=dict(seeti="शुरू करें दबाएँ, माइक की अनुमति दें और पहले 5 सेकंड सीटी न बजाएँ।", umpire="कैमरा चालू करें, पीछे खड़े हों और इशारा एक सेकंड रोकें। अगले इशारे से पहले सीधे खड़े हों।", note="नोट को कैमरे के पास एक सेकंड रोकें। यह असली या नकली नहीं पहचानता।"),
 target="कितनी सीटी चाहिए?", gap="दो सीटी के बीच कम से कम अंतर (सेकंड)",
 js=dict(voice="hi-IN", start="शुरू करें", stop="रोकें", again="दोबारा शुरू करें", press="शुरू करें दबाएँ", limit="सीमा", adv="उन्नत सेटिंग",
  calib="पृष्ठभूमि की आवाज़ सुन रहा हूँ...", listen="सुन रहा हूँ...", done="🔥 गैस बंद करें!", error="गड़बड़ी", loading="कैमरा चालू हो रहा है", ready="दिखाइए", undo="पिछला हटाएँ", repeat="दोबारा बोलें", rupees="रुपये", total="कुल रकम",
  calls=dict(out="आउट!", six="छक्का!", four="चौका!", wide="वाइड गेंद", noball="नो बॉल"),
  words={"10":"दस","20":"बीस","50":"पचास","100":"सौ","200":"दो सौ","500":"पाँच सौ"})),
"English": dict(
 home="🏠 Home", seeti="🍲 Whistle Counter", umpire="🏏 AI Umpire", note="💵 Note Friend",
 title="Desi AI", tag="Three smart helpers for everyday life", open="Open", back="← Home", choose="Choose a project",
 info=dict(seeti="Counts cooker whistles and reminds you to turn off the gas.", umpire="Reads umpire signals and keeps the score.", note="Looks at a note and says its value."),
 help=dict(seeti="Press Start, allow the mic and keep the first 5 seconds free of whistles.", umpire="Start the camera, step back and hold a signal for one second. Stand normally before the next one.", note="Hold a note near the camera for one second. It cannot detect fake notes."),
 target="How many whistles?", gap="Minimum gap between two whistles (seconds)",
 js=dict(voice="en-IN", start="Start", stop="Stop", again="Start again", press="Press Start", limit="Limit", adv="Advanced",
  calib="Listening to the background...", listen="Listening...", done="🔥 Turn off the gas!", error="Error", loading="Starting the camera", ready="Show me", undo="Undo", repeat="Say again", rupees="rupees", total="Total",
  calls=dict(out="OUT!", six="SIX!", four="FOUR!", wide="Wide ball", noball="No ball"),
  words={"10":"Ten","20":"Twenty","50":"Fifty","100":"One hundred","200":"Two hundred","500":"Five hundred"}))}

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap');

/* Base App Background & Readable Text */
.stApp {
    background: radial-gradient(at 20% 20%, #3b2a7a99, transparent 50%),
                radial-gradient(at 80% 30%, #0f766e88, transparent 50%),
                radial-gradient(at 50% 90%, #86198f77, transparent 50%),
                #0b0b12;
    background-size: 160% 160%;
    animation: aurora 14s ease-in-out infinite alternate;
    font-family: 'Inter', 'Noto Sans Devanagari', sans-serif;
    color: #f8fafc !important;
}

@keyframes aurora {
    to { background-position: 100% 60%; }
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Global Typography Visibility Fix */
.stApp p, .stApp span, .stApp label, .stApp div, .stApp h1, .stApp h2, .stApp h3 {
    color: #f1f5f9;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background: rgba(15, 16, 26, 0.85) !important;
    backdrop-filter: blur(16px);
    border-right: 1px solid rgba(255, 255, 255, 0.12);
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #f1f5f9 !important;
    font-size: 1rem !important;
}

/* Main Container Padding */
.block-container {
    max-width: 1100px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Hero Section */
.hero {
    background: linear-gradient(90deg, #ffffff, #c7d2fe, #5eead4, #ffffff);
    background-size: 300%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    color: #ffffff;
    font-size: clamp(2.2rem, 5vw, 3.2rem);
    font-weight: 700;
    text-align: center;
    letter-spacing: -0.02em;
    line-height: 1.25;
    margin-bottom: 0.4rem;
}
.hero-tag {
    text-align: center;
    font-size: 1.15rem !important;
    color: #e2e8f0 !important;
    font-weight: 400;
    margin-bottom: 2.2rem !important;
    line-height: 1.5;
}

/* Project Cards Alignment & Contrast */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(20, 22, 36, 0.72) !important;
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.18) !important;
    border-radius: 20px !important;
    padding: 1.5rem 1.25rem !important;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    transition: transform 0.35s cubic-bezier(.22, 1, .36, 1), border-color 0.35s ease;
}
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    transform: translateY(-5px);
    border-color: rgba(94, 234, 212, 0.6) !important;
}

.card-content {
    text-align: center;
    margin-bottom: 1.25rem;
}
.card-icon {
    font-size: 2.6rem;
    line-height: 1.2;
    margin-bottom: 0.6rem;
}
.card-title {
    font-size: 1.35rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 0.5rem;
    line-height: 1.35;
}
.card-desc {
    font-size: 1rem;
    color: #cbd5e1;
    line-height: 1.55;
    min-height: 3.1em;
}

/* Buttons */
.stButton > button {
    border-radius: 12px !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    padding: 0.55rem 1.2rem !important;
    transition: all 0.25s ease !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #6366f1, #14b8a6) !important;
    color: #ffffff !important;
    border: none !important;
}
.stButton > button[kind="primary"]:hover {
    opacity: 0.92;
    box-shadow: 0 4px 16px rgba(99, 102, 241, 0.4);
}
.stButton > button[kind="secondary"] {
    background: rgba(255, 255, 255, 0.1) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(255, 255, 255, 0.25) !important;
}

/* Info Box & Inputs on Tool Pages */
div[data-testid="stAlert"] {
    background: rgba(30, 41, 59, 0.85) !important;
    border: 1px solid rgba(94, 234, 212, 0.45) !important;
    border-radius: 14px !important;
}
div[data-testid="stAlert"] p {
    color: #f1f5f9 !important;
    font-size: 1.05rem !important;
    line-height: 1.5;
}

/* Entry Animations */
.hero, .hero-tag, div[data-testid="stColumn"] {
    animation: fadeInUp 0.7s cubic-bezier(.22, 1, .36, 1) both;
}
div[data-testid="stColumn"]:nth-child(2) { animation-delay: 0.08s; }
div[data-testid="stColumn"]:nth-child(3) { animation-delay: 0.16s; }

@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}

@media (prefers-reduced-motion: reduce) {
    * { animation: none !important; transition: none !important; }
}
</style>""", unsafe_allow_html=True)

lang = st.sidebar.radio("भाषा / Language", list(TEXT), horizontal=True)
L = TEXT[lang]

def go(name):
    st.session_state.page = name

page = st.sidebar.radio(L["choose"], ["home", "seeti", "umpire", "note"], format_func=L.get, key="page")

if page == "home":
    st.markdown(f"<div class='hero'>{L['title']}</div><p class='hero-tag'>{L['tag']}</p>", unsafe_allow_html=True)
    for col, name in zip(st.columns(3, gap="large"), ["seeti", "umpire", "note"]):
        with col, st.container(border=True):
            icon, label = L[name].split(" ", 1)
            st.markdown(f"""
            <div class="card-content">
                <div class="card-icon">{icon}</div>
                <div class="card-title">{label}</div>
                <div class="card-desc">{L['info'][name]}</div>
            </div>
            """, unsafe_allow_html=True)
            st.button(L["open"], key="b" + name, on_click=go, args=(name,), type="primary", use_container_width=True)
    st.stop()

st.button(L["back"], on_click=go, args=("home",))
st.header(L[page])
st.info(L["help"][page])

T = dict(L["js"])
if page == "seeti":
    c1, c2 = st.columns(2, gap="large")
    with c1:
        T["target"] = st.number_input(L["target"], 1, 10, 3)
    with c2:
        T["gap"] = st.slider(L["gap"], 2, 60, 10)

getattr(widgets, page)(T)