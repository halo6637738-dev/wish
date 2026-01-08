import streamlit as st
import database as db
from datetime import datetime
import base64

# --- UI CONFIGURATION & CUSTOM CSS ---
st.set_page_config(page_title="The Memory Kernel", page_icon="🛡️", layout="centered")

def get_video_background_html():
    with open("video.b64", "r") as f:
        video_base64 = f.read()
    
    html = f"""
    <style>
        #video-background {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            object-fit: cover;
            z-index: -2;
        }}
        #video-overlay {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background-color: rgba(0, 0, 0, 0.5); /* Semi-transparent black overlay */
            z-index: -1;
        }}
    </style>
    <div id="video-overlay"></div>
    <video autoplay loop muted id="video-background">
        <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
    </video>
    """
    return html

def load_css():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400..700;1,400..700&display=swap');

        body {
            color: #EAEAEA; /* Light text for readability on dark background */
            font-family: 'Lora', serif;
        }

        .stApp {
            background: transparent;
        }

        h1, h2, h3 {
            color: #FFFFFF;
        }
        h1 {
            font-size: 2.4rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.5);
            padding-bottom: 0.5rem;
        }

        /* Buttons */
        .stButton>button {
            border: 1px solid rgba(255, 255, 255, 0.8);
            background-color: transparent;
            color: rgba(255, 255, 255, 0.8);
            padding: 10px 20px;
            border-radius: 8px;
            font-weight: bold;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background-color: rgba(255, 255, 255, 0.8);
            color: #000000;
        }
        .stButton>button:focus {
            box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.8);
        }
        .stButton [data-testid="stColumn"]:nth-child(2) button {
            border-color: #C08081;
            color: #C08081;
        }
        .stButton [data-testid="stColumn"]:nth-child(2) button:hover {
            background-color: #C08081;
            color: #FFFFFF;
        }

        /* Text inputs and text areas */
        .stTextInput input, .stTextArea textarea {
            background-color: rgba(0, 0, 0, 0.3);
            color: #EAEAEA;
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 8px;
        }
        .stTextInput input:focus, .stTextArea textarea:focus {
            border-color: rgba(255, 255, 255, 0.8);
            box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.8);
        }

        /* Expander for memories */
        .stExpander {
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 8px;
            background-color: rgba(0, 0, 0, 0.3);
        }
        .stExpander header {
            color: #FFFFFF;
            font-weight: bold;
        }
        .stExpander [data-testid="stExpanderDetails"] {
            background-color: transparent;
        }
        .st-emotion-cache-p5msec {
            color: #999999;
        }
    </style>
    """, unsafe_allow_html=True)

load_css()
db.init_db()

# --- STATE MANAGEMENT ---
if 'page' not in st.session_state:
    st.session_state.page = 'view_all'
if 'memory_to_edit' not in st.session_state:
    st.session_state.memory_to_edit = None

# --- PAGE ROUTER ---

# ----- EDIT PAGE -----
def page_edit_memory():
    st.markdown(get_video_background_html(), unsafe_allow_html=True)
    st.header("✏️ Nurture Your Memory")
    memory = db.get_memory(st.session_state.memory_to_edit)
    
    if memory:
        with st.form(key="edit_form"):
            new_title = st.text_input("Memory Title", value=memory[1])
            new_story = st.text_area("Story", value=memory[2], height=250)
            
            submit_button = st.form_submit_button(label="💾 Save Nurtured Changes")

            if submit_button:
                if new_title and new_story:
                    db.update_memory(st.session_state.memory_to_edit, new_title, new_story)
                    st.success("Your memory has been beautifully nurtured!")
                    st.session_state.page = 'view_all'
                    st.session_state.memory_to_edit = None
                    st.rerun()
                else:
                    st.warning("Title and story cannot be empty.")
    
    if st.button("↩️ Back to Garden"):
        st.session_state.page = 'view_all'
        st.session_state.memory_to_edit = None
        st.rerun()

# ----- VIEW ALL PAGE -----
def page_view_all_memories():
    st.markdown(get_video_background_html(), unsafe_allow_html=True)
    st.title("💖 Tiyasha's Memory Garden 💖")
    st.write("Welcome to your private space, Tiyasha. Think of this as a special garden where every memory you plant grows and stays safe, just for you.")
    st.markdown("---")

    # --- ADD NEW MEMORY FORM ---
    with st.expander("✨ Plant a New Memory ✨", expanded=False):
        with st.form(key="add_form", clear_on_submit=True):
            title = st.text_input("What is this memory called?")
            story = st.text_area("Dump the story here...", height=150)
            submit_button = st.form_submit_button(label="🌷 Plant it in the Garden")

            if submit_button:
                if title and story:
                    db.add_memory(title, story)
                    st.success("Your beautiful memory has been planted safely!")
                    st.rerun()
                else:
                    st.warning("Please provide both a title and a story.")
    
    st.markdown("---")
    st.header("Your Garden of Memories")

    # --- DISPLAY MEMORIES ---
    all_memories = db.get_all_memories()
    if not all_memories:
        st.info("Your garden is empty right now! Start by planting a new memory above.")
    else:
        for memory in all_memories:
            mem_id, mem_title, mem_story, mem_timestamp = memory
            with st.expander(f"{mem_title} ({mem_timestamp})"):
                st.write(mem_story)
                
                col1, col2 = st.columns([1, 1])
                with col1:
                    if st.button("✏️ Tend to this Memory", key=f"edit_{mem_id}"):
                        st.session_state.page = 'edit'
                        st.session_state.memory_to_edit = mem_id
                        st.rerun()
                with col2:
                    if st.button("🗑️ Remove this Memory", key=f"delete_{mem_id}"):
                        db.delete_memory(mem_id)
                        st.rerun()

    st.markdown("---")
    st.caption("Lovingly crafted for Tiyasha by Vinay | A place where your stories blossom, forever safe and cherished.")


# --- MAIN LOGIC ---
if st.session_state.page == 'view_all':
    page_view_all_memories()
elif st.session_state.page == 'edit':
    page_edit_memory()