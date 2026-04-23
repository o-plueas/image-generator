import streamlit as st
import requests
from PIL import Image
from io import BytesIO

st.set_page_config(page_title="AI Image Generator", layout="wide")

st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

        [data-testid="stAppViewContainer"] {
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e) !important;
        }
        [data-testid="stMain"], [data-testid="block-container"] {
            background: transparent !important;
            padding: 1rem 2rem !important;
            max-width: 100% !important;
        }

        #MainMenu, footer, header { visibility: hidden; }

        .top-bar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 1rem;
        }
        .app-title {
            font-size: 1.4rem;
            font-weight: 700;
            background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
        }
        .badge {
            background: rgba(167,139,250,0.12);
            color: #a78bfa;
            border: 1px solid rgba(167,139,250,0.25);
            padding: 3px 12px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 500;
        }

        .stTextArea textarea {
            background: rgba(255,255,255,0.06) !important;
            color: white !important;
            border: 1px solid rgba(167,139,250,0.3) !important;
            border-radius: 10px !important;
            font-size: 0.88rem !important;
            resize: none !important;
        }
        .stTextArea textarea:focus {
            border-color: #a78bfa !important;
            box-shadow: 0 0 0 2px rgba(167,139,250,0.15) !important;
        }
        .stTextArea textarea::placeholder { color: #475569 !important; }

        .stSelectbox > div > div {
            background: rgba(255,255,255,0.06) !important;
            color: white !important;
            border: 1px solid rgba(167,139,250,0.3) !important;
            border-radius: 8px !important;
            font-size: 0.85rem !important;
        }

        label, .stSelectbox label, .stTextArea label {
            color: #94a3b8 !important;
            font-size: 0.72rem !important;
            font-weight: 500 !important;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .stButton > button {
            width: 100%;
            padding: 0.6rem 1rem !important;
            background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
            color: white !important;
            border: none !important;
            border-radius: 10px !important;
            font-size: 0.92rem !important;
            font-weight: 600 !important;
        }
        .stButton > button:hover {
            opacity: 0.88 !important;
            transform: translateY(-1px);
        }

        .stDownloadButton > button {
            width: 100%;
            padding: 0.5rem !important;
            background: rgba(5,150,105,0.85) !important;
            color: white !important;
            border: none !important;
            border-radius: 8px !important;
            font-size: 0.82rem !important;
            margin-top: 0.5rem;
        }

        .stImage img {
            border-radius: 12px !important;
            border: 1px solid rgba(167,139,250,0.25) !important;
            max-height: 62vh !important;
            width: auto !important;
            max-width: 100% !important;
            object-fit: contain;
            display: block;
            margin: auto;
        }

        .placeholder {
            width: 100%;
            height: 62vh;
            background: rgba(255,255,255,0.02);
            border: 2px dashed rgba(167,139,250,0.15);
            border-radius: 14px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: #334155;
            font-size: 0.82rem;
            gap: 0.5rem;
        }

        .model-hint {
            color: #475569;
            font-size: 0.74rem;
            margin: 0.2rem 0 0 0;
        }

        .divider {
            border: none;
            border-top: 1px solid rgba(255,255,255,0.06);
            margin: 0.75rem 0;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="top-bar">
        <p class="app-title">AI Image Generator</p>
        <span class="badge">Powered by Pollinations AI</span>
    </div>
""", unsafe_allow_html=True)

left, right = st.columns([1, 1], gap="large")

with left:
    prompt = st.text_area(
        "Prompt",
        height=100,
        placeholder="e.g. A futuristic city at night, neon lights, cinematic..."
    )

    c1, c2 = st.columns(2)
    with c1:
        selected_size = st.selectbox("Size", ["512x512", "768x768", "1024x1024"], index=1)
    with c2:
        model_options = ["flux", "turbo", "flux-realism", "flux-anime", "flux-3d"]
        selected_model = st.selectbox("Style", model_options)

    hints = {
        "flux": "General purpose, best quality",
        "turbo": "Fastest generation",
        "flux-realism": "Photorealistic images",
        "flux-anime": "Anime & manga style",
        "flux-3d": "3D rendered style"
    }
    st.markdown(f'<p class="model-hint">{hints[selected_model]}</p>', unsafe_allow_html=True)
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    generate = st.button("✦ Generate Image")

with right:
    if generate:
        if not prompt:
            st.warning("Please enter a prompt first.")
        else:
            with st.spinner("Generating..."):
                try:
                    width, height = selected_size.split("x")
                    url = (
                        f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}"
                        f"?width={width}&height={height}&model={selected_model}&nologo=true"
                    )
                    resp = requests.get(url, timeout=60)
                    image = Image.open(BytesIO(resp.content))

                    st.image(image, use_container_width=True)

                    buf = BytesIO()
                    image.save(buf, format="PNG")
                    st.download_button(
                        label="⬇ Download Image",
                        data=buf.getvalue(),
                        file_name="ai_generated.png",
                        mime="image/png"
                    )
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    else:
        st.markdown("""
            <div class="placeholder">
                <span style="font-size:2rem; opacity:0.2"></span>
                <span style="color:white">Your image appears here</span>
                <span style="font-size:0.7rem; color:white">Enter a prompt and click Generate</span>
            </div>
        """, unsafe_allow_html=True)


        
        
