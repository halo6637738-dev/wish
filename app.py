import streamlit as st
import database as db
from datetime import datetime

# --- UI CONFIGURATION & CUSTOM CSS ---
st.set_page_config(page_title="The Memory Kernel", page_icon="🛡️", layout="centered")

def load_css():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400..700;1,400..700&display=swap');

        /* --- A More Mature & Elegant Theme by Vinay's Assistant --- */

        /*
        VINAY'S NOTE FOR THE FUTURE:
        I've used a subtle gradient for the background to give it a warm, paper-like feel.
        If you find a beautiful background image you'd like to use instead,
        you can replace the 'background-image' line below.
        Just find the image URL and replace the gradient like this:
        background-image: url('PASTE_YOUR_IMAGE_URL_HERE');
        */

        body {
            color: #363636; /* Darker text for better readability on light paper */
            background-image: linear-gradient(to top, #f3ede2 0%, #f9f6f1 100%);
            font-family: 'Lora', serif; /* Elegant, book-like font */
        }
        .stApp {
            background-image: linear-gradient(to top, #f3ede2 0%, #f9f6f1 100%);
        }
        .st-emotion-cache-16txtl3 {
            padding-top: 2rem;
        }

        /* Title and Headers */
        h1, h2, h3 {
            color: #363636;
        }
        h1 {
            font-size: 2.4rem;
            border-bottom: 1px solid #BEB29A;
            padding-bottom: 0.5rem;
        }

        /* Buttons */
        .stButton>button {
            border: 1px solid #BEB29A;
            background-color: transparent;
            color: #BEB29A;
            padding: 10px 20px;
            border-radius: 8px;
            font-weight: bold;
            transition: all 0.3s ease;
        }
        .stButton>button:hover {
            background-color: #BEB29A;
            color: #FFFFFF;
        }
        .stButton>button:focus {
            box-shadow: 0 0 0 2px #BEB29A;
        }
        /* Specific styling for delete button */
        .stButton [data-testid="stColumn"]:nth-child(2) button {
            border-color: #C08081; /* Dusty rose */
            color: #C08081;
        }
        .stButton [data-testid="stColumn"]:nth-child(2) button:hover {
            background-color: #C08081;
            color: #FFFFFF;
        }

        /* Text inputs and text areas */
        .stTextInput input, .stTextArea textarea {
            background-color: #FFFFFF;
            color: #363636;
            border: 1px solid #DCDCDC;
            border-radius: 8px;
        }
        .stTextInput input:focus, .stTextArea textarea:focus {
            border-color: #BEB29A;
            box-shadow: 0 0 0 1px #BEB29A;
        }

        /* Expander for memories */
        .stExpander {
            border: 1px solid #DCDCDC;
            border-radius: 8px;
            background-color: #FFFFFF;
        }
        .stExpander header {
            color: #363636;
            font-weight: bold;
        }
        .stExpander [data-testid="stExpanderDetails"] {
            background-color: #FFFFFF;
        }
        .st-emotion-cache-p5msec {
            color: #999999; /* Softer timestamp color */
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