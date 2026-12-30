import streamlit as st
import widgets

st.set_page_config(page_title="AI Umpire", page_icon="🏏")

TEXT = {
    "हिन्दी": dict(title="🏏 AI अंपायर",
        help="कैमरा चालू करें, पीछे खड़े हों और इशारा एक सेकंड रोकें। अगले इशारे से पहले सीधे खड़े हों।",
        js=dict(voice="hi-IN", start="शुरू करें", press="शुरू करें दबाएँ", undo="पिछला हटाएँ", loading="कैमरा चालू हो रहा है",
                ready="दिखाइए", error="गड़बड़ी", calls=dict(out="आउट!", six="छक्का!", four="चौका!", wide="वाइड गेंद", noball="नो बॉल"))),
    "English": dict(title="🏏 AI Umpire",
        help="Start the camera, step back and hold a signal for one second. Stand normally before the next one.",
        js=dict(voice="en-IN", start="Start", press="Press Start", undo="Undo", loading="Starting the camera",
                ready="Show me", error="Error", calls=dict(out="OUT!", six="SIX!", four="FOUR!", wide="Wide ball", noball="No ball"))),
}

L = TEXT[st.sidebar.radio("भाषा / Language", list(TEXT), horizontal=True)]
st.header(L["title"])
st.info(L["help"])
widgets.umpire(L["js"])
