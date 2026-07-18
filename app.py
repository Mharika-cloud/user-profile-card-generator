import streamlit as st
import re
import json
import requests
import base64
import os
from io import BytesIO
from PIL import Image
from streamlit_option_menu import option_menu

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Profile Card Generator", page_icon="📇", layout="wide", initial_sidebar_state="expanded")

# --- INITIALIZE SESSION STATE ---
if 'theme' not in st.session_state:
    st.session_state.theme = 'Dark'

def reset_form():
    """Clears all form inputs stored in the session state."""
    keys_to_reset = ['f_name', 'f_email', 'f_loc', 'f_git', 'f_img', 'f_prof', 'f_phone', 'f_skills', 'f_link', 'f_port', 'f_bio']
    for key in keys_to_reset:
        if key in st.session_state:
            st.session_state[key] = ""

# --- UTILITY FUNCTIONS ---
def get_image_base64(image_path):
    """Reads a local image and converts it to a base64 string."""
    try:
        if os.path.exists(image_path):
            with open(image_path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode('utf-8')
    except Exception:
        pass
    return ""

def fetch_image_from_url(url):
    """Fetches an image from a URL and converts it to a base64 string."""
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            img = Image.open(BytesIO(response.content))
            # Convert to RGB to avoid issues with saving alpha channels as JPEG/PNG interchangeably
            if img.mode != 'RGB' and img.mode != 'RGBA':
                img = img.convert('RGBA')
            buffered = BytesIO()
            img.save(buffered, format="PNG")
            return base64.b64encode(buffered.getvalue()).decode('utf-8')
    except Exception:
        pass
    return None

def validate_email(email):
    """Validates email format using regex."""
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
    """Validates phone number format allowing digits, spaces, hyphens, plus, parens."""
    return re.match(r"^\+?[\d\s\-\(\)\.]{7,20}$", phone)

def validate_url(url):
    """Validates URL format."""
    return url == "" or re.match(r"^https?://.*", url)

def get_html_card(data, b64_img, theme):
    """Generates the HTML structure for the glassmorphism profile card."""
    if theme == 'Dark':
        card_bg = "rgba(30, 41, 59, 0.65)"
        text_color = "#f8fafc"
        text_muted = "#94a3b8"
        border_color = "rgba(255, 255, 255, 0.15)"
        btn_bg = "#6366f1"
        shadow_color = "rgba(0, 0, 0, 0.5)"
    else:
        card_bg = "rgba(255, 255, 255, 0.85)"
        text_color = "#0f172a"
        text_muted = "#475569"
        border_color = "rgba(0, 0, 0, 0.08)"
        btn_bg = "#3b82f6"
        shadow_color = "rgba(0, 0, 0, 0.08)"

    skills_html = "".join([
        f"<span style='background: {btn_bg}; color: #ffffff; padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600; box-shadow: 0 2px 4px {shadow_color}; margin: 4px; display: inline-block;'>{skill.strip()}</span>" 
        for skill in data['Skills'].split(",") if skill.strip()
    ])

    buttons_html = ""
    if data['GitHub URL']:
        buttons_html += f"<a href='{data['GitHub URL']}' target='_blank' class='social-btn-profile'>GitHub</a>"
    if data['LinkedIn URL']:
        buttons_html += f"<a href='{data['LinkedIn URL']}' target='_blank' class='social-btn-profile'>LinkedIn</a>"
    if data['Portfolio URL']:
        buttons_html += f"<a href='{data['Portfolio URL']}' target='_blank' class='social-btn-profile'>Portfolio</a>"

    html = f"""
    <style>
    .card-container {{
        display: flex;
        justify-content: center;
        padding: 20px;
    }}
    .glass-card-profile {{
        background: {card_bg};
        box-shadow: 0 10px 40px {shadow_color};
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 24px;
        border: 1px solid {border_color};
        padding: 40px;
        text-align: center;
        color: {text_color};
        width: 100%;
        max-width: 550px;
        font-family: 'Inter', 'Segoe UI', sans-serif;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }}
    .glass-card-profile:hover {{
        transform: translateY(-5px);
        box-shadow: 0 15px 50px {shadow_color};
    }}
    .profile-img-styled {{
        width: 150px;
        height: 150px;
        border-radius: 50%;
        object-fit: cover;
        border: 4px solid {btn_bg};
        margin-bottom: 20px;
        box-shadow: 0 8px 20px {shadow_color};
    }}
    .profile-name-styled {{
        margin: 0;
        font-size: 32px;
        font-weight: 800;
        letter-spacing: -0.5px;
    }}
    .profile-title-styled {{
        margin: 10px 0 15px;
        font-size: 18px;
        font-weight: 600;
        color: {btn_bg};
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }}
    .profile-bio-styled {{
        font-size: 16px;
        margin-bottom: 25px;
        color: {text_muted};
        line-height: 1.6;
    }}
    .profile-details-styled {{
        text-align: left;
        margin-bottom: 25px;
        font-size: 15px;
        color: {text_color};
        background: rgba(0,0,0,0.03);
        padding: 15px 20px;
        border-radius: 12px;
    }}
    .social-btn-profile {{
        background: transparent;
        color: {text_color};
        text-decoration: none;
        padding: 10px 24px;
        border-radius: 30px;
        font-weight: 600;
        font-size: 14px;
        border: 2px solid {border_color};
        transition: all 0.3s ease;
        display: inline-block;
        margin: 5px;
    }}
    .social-btn-profile:hover {{
        background: {btn_bg};
        color: #ffffff;
        border-color: {btn_bg};
        transform: translateY(-2px);
    }}
    </style>
    
    <div class="card-container">
        <div class="glass-card-profile">
            <img src="data:image/png;base64,{b64_img}" alt="Profile Image" class="profile-img-styled">
            <h2 class="profile-name-styled">{data['Full Name']}</h2>
            <h4 class="profile-title-styled">{data['Profession']}</h4>
            <p class="profile-bio-styled">{data['Bio']}</p>
            
            <div class="profile-details-styled">
                <p style="margin: 8px 0;">📧 <strong>Email:</strong> {data['Email']}</p>
                <p style="margin: 8px 0;">📞 <strong>Phone:</strong> {data['Phone Number']}</p>
                <p style="margin: 8px 0;">📍 <strong>Location:</strong> {data['Location']}</p>
            </div>
            
            <div style="margin-bottom: 25px;">
                {skills_html}
            </div>
            
            <div>
                {buttons_html}
            </div>
        </div>
    </div>
    """
    return html

# --- CUSTOM CSS ---
def apply_custom_css():
    """Injects custom global CSS to override Streamlit defaults with modern aesthetics."""
    theme = st.session_state.theme
    
    if theme == 'Dark':
        bg_gradient = "linear-gradient(135deg, #0f172a 0%, #1e293b 100%)"
        text_color = "#f8fafc"
    else:
        bg_gradient = "linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%)"
        text_color = "#0f172a"

    css = f"""
    <style>
    /* App background */
    [data-testid="stAppViewContainer"] {{
        background: {bg_gradient};
        color: {text_color};
    }}
    
    /* Remove top padding for a cleaner look */
    .block-container {{
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
    }}
    
    /* Global button styling */
    .stButton>button {{
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }}
    .stButton>button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }}
    
    /* Download button specific overrides */
    .stDownloadButton>button {{
        width: 100%;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

apply_custom_css()

# --- SIDEBAR ---
with st.sidebar:
    if os.path.exists("assets/logo.png"):
        st.image("assets/logo.png", width="stretch")
    else:
        st.markdown("## 📇 Profile Generator")
        
    st.markdown("---")
    
    selected = option_menu(
        menu_title="Navigation",
        options=["Home", "Generate Profile", "About"],
        icons=["house", "card-heading", "info-circle"],
        menu_icon="cast",
        default_index=0,
    )
    
    st.markdown("---")
    st.session_state.theme = st.radio(
        "UI Theme", 
        ["Dark", "Light"], 
        index=0 if st.session_state.theme == 'Dark' else 1
    )
    st.markdown("---")
    st.markdown("### 📇 Project Info")
    st.caption("A professional User Profile Card Generator built entirely with Streamlit & Python.")

# --- ROUTING ---
if selected == "Home":
    st.title("🌟 Welcome to the Profile Card Generator")
    st.markdown("""
    **Create stunning, professional, glassmorphism-styled profile cards in seconds!**
    
    This application allows you to input your professional details and generate a beautiful profile card that you can download in multiple formats (HTML, JSON, TXT).
    
    ### Features:
    - ✨ **Modern Glassmorphism UI**
    - 🌓 **Dark & Light Mode Toggle**
    - 🛡️ **Form Validation**
    - 📥 **Export to HTML, JSON, TXT**
    - 📱 **Fully Responsive Layout**
    
    👈 *Select **Generate Profile** from the sidebar to get started!*
    """)
    
    if os.path.exists("assets/logo.png"):
        col1, col2, col3 = st.columns([1,2,1])
        with col2:
            st.image("assets/logo.png", width="stretch")

elif selected == "Generate Profile":
    st.title("⚙️ Generate Your Profile Card")
    st.markdown("Fill out the form below to create your custom profile card.")
    
    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name *", key="f_name")
            email = st.text_input("Email *", key="f_email")
            location = st.text_input("Location", key="f_loc")
            github = st.text_input("GitHub URL", key="f_git")
            img_url = st.text_input("Profile Image URL", key="f_img")
        with col2:
            profession = st.text_input("Profession *", key="f_prof")
            phone = st.text_input("Phone Number *", key="f_phone")
            skills = st.text_input("Skills (comma separated)", key="f_skills")
            linkedin = st.text_input("LinkedIn URL", key="f_link")
            portfolio = st.text_input("Portfolio URL", key="f_port")
            
        bio = st.text_area("Bio", key="f_bio")
        
        submitted = st.form_submit_button("Generate Profile", type="primary")
        
    # Reset button placed outside form to clear state
    st.button("Reset Form", on_click=reset_form, type="secondary")
        
    if submitted:
        errors = []
        if not name:
            errors.append("Full Name is required.")
        if not profession:
            errors.append("Profession is required.")
        if not email or not validate_email(email):
            errors.append("A valid Email is required.")
        if not phone or not validate_phone(phone):
            errors.append("A valid Phone Number is required.")
        if img_url and not validate_url(img_url):
            errors.append("Profile Image URL is invalid.")
        if github and not validate_url(github):
            errors.append("GitHub URL is invalid.")
        if linkedin and not validate_url(linkedin):
            errors.append("LinkedIn URL is invalid.")
        if portfolio and not validate_url(portfolio):
            errors.append("Portfolio URL is invalid.")
            
        if errors:
            for error in errors:
                st.error(error)
        else:
            st.success("✅ Profile Card Generated Successfully!")
            
            # Image Processing with robust fallback
            b64_img = None
            if img_url:
                b64_img = fetch_image_from_url(img_url)
            
            if not b64_img:
                if os.path.exists("assets/default_avatar.png"):
                    b64_img = get_image_base64("assets/default_avatar.png")
                else:
                    # Generate a professional placeholder if no local default exists
                    name_query = name.replace(' ', '+') if name else 'User'
                    fallback_url = f"https://ui-avatars.com/api/?name={name_query}&background=random&size=150"
                    b64_img = fetch_image_from_url(fallback_url)
                
            # Prepare Data dictionary
            profile_data = {
                "Full Name": name,
                "Profession": profession,
                "Bio": bio,
                "Email": email,
                "Phone Number": phone,
                "Location": location,
                "Skills": skills,
                "GitHub URL": github,
                "LinkedIn URL": linkedin,
                "Portfolio URL": portfolio,
                "Image URL": img_url if img_url else "default_avatar.png"
            }
            
            # Render Card
            html_card = get_html_card(profile_data, b64_img, st.session_state.theme)
            st.markdown(html_card, unsafe_allow_html=True)
            
            # Downloads Section
            st.markdown("---")
            st.markdown("### 📥 Download Options")
            d_col1, d_col2, d_col3 = st.columns(3)
            
            json_str = json.dumps(profile_data, indent=4)
            d_col1.download_button(
                label="Download JSON",
                data=json_str,
                file_name="profile.json",
                mime="application/json",
                width="stretch"
            )
            
            txt_str = "\n".join([f"{k}: {v}" for k, v in profile_data.items()])
            d_col2.download_button(
                label="Download TXT",
                data=txt_str,
                file_name="profile.txt",
                mime="text/plain",
                width="stretch"
            )
            
            d_col3.download_button(
                label="Download HTML Card",
                data=html_card,
                file_name="profile_card.html",
                mime="text/html",
                width="stretch"
            )

elif selected == "About":
    st.title("ℹ️ About the Project")
    st.markdown("""
    **User Profile Card Generator** is a professional portfolio tool built using Python and Streamlit.
    
    **Developer:** Professional AI Assistant  
    **Version:** 1.0.1 (Refactored UI/UX)
    
    ### Features Implemented:
    - ✅ **Modern Glassmorphism UI** with optimized contrast and spacing.
    - ✅ **Responsive Design** across the form, card, and layout.
    - ✅ **Advanced Form Validations** with regex checking.
    - ✅ **Dynamic Image Fetching** with a smart API fallback for missing avatars.
    - ✅ **Export functionalities** (JSON, HTML, TXT) with consistent button styling.
    - ✅ **Zero Deprecation Warnings** (e.g., using `use_container_width=True`).
    
    This app demonstrates how powerful Streamlit can be for building quick, beautiful, and functional web applications without any external frontend frameworks.
    """)
