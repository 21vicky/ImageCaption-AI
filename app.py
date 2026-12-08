import streamlit as st
from PIL import Image
from caption_engine import generate_caption
import hashlib

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ImageCaption AI",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION STATE
# ==========================================

if "caption" not in st.session_state:
    st.session_state.caption = None

if "image_id" not in st.session_state:
    st.session_state.image_id = None

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main background */

.stApp {
    background-color: #080d19;
    color: #f1f5f9;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #101a2d;
    border-right: 1px solid #263650;
}

/* Headings */

h1, h2, h3 {
    color: #f8fafc !important;
}

/* Hero title */

.hero-title {
    font-size: 52px;
    font-weight: 800;
    text-align: center;
    letter-spacing: -2px;
    background: linear-gradient(
        90deg,
        #60a5fa,
        #a78bfa,
        #38bdf8
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Hero subtitle */

.hero-subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Hero badge */

.hero-badge {
    text-align: center;
    color: #93c5fd;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

/* Caption card */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #334766;
    border-radius: 15px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );
    color: white;
    border: 1px solid #5278d0;
    border-radius: 10px;
    min-height: 45px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border-color: #93c5fd;
    transform: translateY(-2px);
}

/* File uploader */

[data-testid="stFileUploader"] {
    background-color: #111d32;
    border: 1px dashed #5278a8;
    border-radius: 12px;
    padding: 12px;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #111d32;
    border: 1px solid #293c59;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #93c5fd;
}

/* Footer */

.footer-text {
    text-align: center;
    color: #64748b;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🖼️ ImageCaption AI")

    st.caption("INTELLIGENT IMAGE UNDERSTANDING")

    st.divider()

    st.subheader("🚀 About Project")

    st.write(
        "An AI-powered image captioning application "
        "that converts visual content into natural language."
    )

    st.divider()

    st.subheader("🧠 AI Model")

    st.write("**BLIP – Base Model**")

    st.caption("Salesforce/blip-image-captioning-base")

    st.divider()

    st.subheader("⚙️ Technologies")

    technologies = [
        "Python",
        "PyTorch",
        "Hugging Face",
        "Transformers",
        "Streamlit",
        "Pillow"
    ]

    for technology in technologies:
        st.write(f"• {technology}")

    st.divider()

    st.subheader("💻 Developer")

    st.write("**Vignesh U.**")

    st.caption("Day 20 – 30 Days AI Project Challenge")

    st.link_button(
        "🐙 Visit GitHub",
        "https://github.com/21vicky",
        use_container_width=True
    )

    st.divider()

    if st.button("🗑️ Clear Results", use_container_width=True):

        st.session_state.caption = None
        st.session_state.image_id = None

        st.rerun()


# ==========================================
# HERO SECTION
# ==========================================

st.markdown(
    '<p class="hero-badge">✨ POWERED BY HUGGING FACE BLIP</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">ImageCaption AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="hero-subtitle">'
    'Transform your images into meaningful descriptions '
    'using artificial intelligence.'
    '</p>',
    unsafe_allow_html=True
)

st.write("")


# ==========================================
# METRICS
# ==========================================

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric("AI Model", "BLIP Base")

with metric2:
    st.metric("AI Task", "Image-to-Text")

with metric3:
    st.metric("Processing", "Local")


st.write("")

st.divider()


# ==========================================
# IMAGE UPLOAD
# ==========================================

st.subheader("📤 Upload Your Image")

uploaded_file = st.file_uploader(
    "Choose an image to analyze",
    type=["jpg", "jpeg", "png", "webp"],
    help="Supported formats: JPG, JPEG, PNG and WEBP."
)


# ==========================================
# IMAGE PROCESSING
# ==========================================

if uploaded_file is not None:

    try:

        image_bytes = uploaded_file.getvalue()

        image_id = hashlib.md5(image_bytes).hexdigest()

        image = Image.open(uploaded_file).convert("RGB")

        # Reset caption when image changes

        if st.session_state.image_id != image_id:

            st.session_state.image_id = image_id
            st.session_state.caption = None

        st.write("")

        # ==================================
        # TWO COLUMN LAYOUT
        # ==================================

        image_col, caption_col = st.columns(
            [1.1, 1],
            gap="large"
        )

        # ==================================
        # IMAGE PREVIEW
        # ==================================

        with image_col:

            with st.container(border=True):

                st.subheader("🖼️ Image Preview")

                st.image(
                    image,
                    use_container_width=True
                )

                st.caption(
                    f"Dimensions: {image.width} × {image.height} pixels"
                )

                st.caption(
                    f"File size: {len(image_bytes) / (1024 * 1024):.2f} MB"
                )

        # ==================================
        # AI CAPTION GENERATOR
        # ==================================

        with caption_col:

            with st.container(border=True):

                st.subheader("🤖 AI Caption Generator")

                st.write(
                    "Let artificial intelligence understand "
                    "your image and generate a description."
                )

                st.write("")

                generate_button = st.button(
                    "✨ Generate AI Caption",
                    use_container_width=True,
                    type="primary"
                )

                if generate_button:

                    try:

                        with st.spinner(
                            "🧠 AI is analyzing your image..."
                        ):

                            caption = generate_caption(image)

                        st.session_state.caption = caption

                        st.success(
                            "Caption generated successfully!"
                        )

                    except Exception as error:

                        st.error(
                            f"Caption generation failed: {error}"
                        )

                # ==================================
                # CAPTION RESULT
                # ==================================

                if st.session_state.caption:

                    st.write("")

                    st.markdown("#### ✨ Generated Description")

                    st.info(st.session_state.caption)

                    # Copy support through Streamlit code block

                    st.caption("📋 Copy your caption using the copy icon below.")

                    st.code(
                        st.session_state.caption,
                        language=None
                    )

                    # Download caption

                    st.download_button(
                        label="⬇️ Download Caption",
                        data=st.session_state.caption,
                        file_name="image_caption.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                else:

                    st.info(
                        "Your generated caption will appear here."
                    )

    except Exception as error:

        st.error(f"Unable to process this image: {error}")


else:

    st.write("")

    with st.container(border=True):

        st.markdown("### 📸 Ready to understand your image?")

        st.write(
            "Upload an image above and let BLIP AI "
            "generate a meaningful description."
        )

        st.caption(
            "Supported formats: JPG • JPEG • PNG • WEBP"
        )


# ==========================================
# HOW IT WORKS
# ==========================================

st.write("")
st.divider()

st.subheader("⚡ How It Works")

step1, step2, step3 = st.columns(3)

with step1:

    with st.container(border=True):

        st.markdown("### 01. 📤 Upload")

        st.write(
            "Upload your image in JPG, PNG or WEBP format."
        )

with step2:

    with st.container(border=True):

        st.markdown("### 02. 🧠 Analyze")

        st.write(
            "The BLIP Transformer model processes your image."
        )

with step3:

    with st.container(border=True):

        st.markdown("### 03. ✨ Generate")

        st.write(
            "Receive a natural-language AI-generated caption."
        )


# ==========================================
# PROJECT INFORMATION
# ==========================================

st.write("")
st.divider()

st.subheader("🧠 About BLIP")

st.write(
    "BLIP (Bootstrapping Language-Image Pre-training) "
    "is a vision-language model developed by Salesforce. "
    "It can perform image captioning and other "
    "vision-language tasks."
)

st.caption(
    "Model: Salesforce/blip-image-captioning-base"
)


# ==========================================
# FOOTER
# ==========================================

st.write("")
st.divider()

st.markdown(
    '<p class="footer-text">'
    'Built with ❤️ by Vignesh U.<br><br>'
    'Python • PyTorch • Hugging Face • BLIP • Streamlit<br><br>'
    'DAY 20 / 30 DAYS AI PROJECT CHALLENGE'
    '</p>',
    unsafe_allow_html=True
)
