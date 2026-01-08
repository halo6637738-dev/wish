import streamlit as st
from datetime import datetime

# UI Configuration
st.set_page_config(page_title="The Memory Kernel", page_icon="🛡️")

# Styling to make it feel like a 'Safety Layer'
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    stTextArea textarea { color: #ffffff !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ Memory Kernel: Zone 0")
st.write("**System Status:** Online | **Encryption:** Human-to-Human | **Storage:** Infinite")

st.markdown("---")

st.info("August was heavy, and I know the laptop is running out of space. This is a private sandbox for the stories that videos can't capture.")

# Memory Input
story_title = st.text_input("What is this memory called?", placeholder="e.g., Sunday morning tea with Dadu")
memory_text = st.text_area("Dump the story here...", height=250, placeholder="Write until the weight feels lighter.")

if memory_text:
    # Creating the 'Analog Backup' - a file she can actually keep forever
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    filename = f"Memory_{timestamp}.txt"
    file_content = f"Title: {story_title}\nDate: {datetime.now().strftime('%B %d, %Y')}\n\n{memory_text}\n\n--- Locked in the Kernel by Vinay ---"
    
    st.write("### 🔒 Ready for Anchor")
    st.download_button(
        label="⬇️ Secure to Local Storage (Analog Backup)",
        data=file_content,
        file_name=filename,
        mime="text/plain",
        help="This saves the memory directly to your device as a light text file. 0KB impact on your laptop's health."
    )

st.markdown("---")
st.caption("Built for Tiyasha by Vinay | No KPIs, no logs, just memory preservation.")
