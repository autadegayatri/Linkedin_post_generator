import streamlit as st
from fewShots import FewShotPosts
from post_generater import generate_post
import time

# Configure page
st.set_page_config(page_title="LinkedIn Post Generator", page_icon="💼", layout="wide")

# Custom CSS for attractive UI
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    .header-title {
        color: #FFFFFF;
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .header-subtitle {
        color: #F0F0F0;
        font-size: 1.1rem;
        text-align: center;
        font-style: italic;
    }
    .selection-card {
        background: #FFFFFF;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin-bottom: 1.5rem;
    }
    .post-container {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        margin-top: 2rem;
    }
    .post-content {
        background: #FFFFFF;
        padding: 2rem;
        border-radius: 10px;
        font-size: 1.1rem;
        line-height: 1.8;
        white-space: pre-wrap;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.2rem;
        font-weight: 600;
        padding: 0.75rem;
        border-radius: 10px;
        border: none;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    .info-box {
        background: #E8F4F8;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Options for length and language
length_options = ["Short", "Medium", "Long"]
length_icons = {"Short": "📝", "Medium": "📄", "Long": "📑"}
language_options = ["English", "Hinglish"]
language_icons = {"English": "🇬🇧", "Hinglish": "🇮🇳"}

# Main app layout
def main():
    # Header with gradient styling
    st.markdown("""
        <div class="main-header">
            <div class="header-title">💼 LinkedIn Post Generator</div>
            <div class="header-subtitle">Craft engaging posts that connect, inspire, and grow your professional network</div>
        </div>
    """, unsafe_allow_html=True)

    # Selection card
    st.markdown('<div class="selection-card">', unsafe_allow_html=True)
    
    fs = FewShotPosts()
    tags = fs.get_tags()
    
    # Create three columns for the dropdowns
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🎯 Select Topic")
        selected_tag = st.selectbox("", options=tags, label_visibility="collapsed", key="topic")

    with col2:
        st.markdown("### 📏 Select Length")
        selected_length = st.selectbox("", options=length_options, label_visibility="collapsed", key="length")

    with col3:
        st.markdown("### 🌐 Select Language")
        selected_language = st.selectbox("", options=language_options, label_visibility="collapsed", key="language")
    
    st.markdown('</div>', unsafe_allow_html=True)

    # Display selected options
    st.markdown(f"""
        <div class="info-box" style="color: #1e3a8a;">
            <strong>📋 Your Selection:</strong> {length_icons.get(selected_length, '')} {selected_length} | 
            {language_icons.get(selected_language, '')} {selected_language} | 
            🎯 {selected_tag}
        </div>
    """, unsafe_allow_html=True)

    # Generate Button
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        if st.button("✨ Generate Post", use_container_width=True):
            with st.spinner('🎨 Crafting your perfect LinkedIn post...'):
                time.sleep(0.5)  # Small delay for better UX
                post = generate_post(selected_length, selected_language, selected_tag)
                
                # Display post in attractive container
                st.markdown("""
                    <div class="post-container">
                        <h2 style="color: #667eea; margin-bottom: 1rem;">✨ Your Generated Post</h2>
                        <div class="post-content">
                """, unsafe_allow_html=True)
                
                st.markdown(post)
                
                st.markdown("</div></div>", unsafe_allow_html=True)
                
                # Easy copy section
                st.markdown("### 📋 Copy Your Post")
                st.text_area(
                    "Select all and copy (Ctrl+A, Ctrl+C):",
                    value=post,
                    height=200,
                    key="post_output",
                    help="Click inside the box, press Ctrl+A to select all, then Ctrl+C to copy"
                )
                st.info("💡 Tip: Click in the box above, press Ctrl+A (or Cmd+A on Mac) to select all, then Ctrl+C (or Cmd+C) to copy!")


# Run the app
if __name__ == "__main__":
    main()
