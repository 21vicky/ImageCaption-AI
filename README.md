# 🖼️ ImageCaption-AI

An AI-powered Image Captioning application that uses **Salesforce BLIP (Bootstrapping Language-Image Pre-training)** to understand images and generate natural-language descriptions.

## 🚀 Features

- Upload images in JPG, JPEG, PNG, and WEBP formats.
- Generate AI-powered image captions.
- Preview uploaded images.
- Copy generated captions.
- Download captions as TXT files.
- Interactive Streamlit interface with a modern dark theme.
- GPU acceleration when CUDA is available.

## 🧠 AI Model

| Detail | Information |
|---|---|
| Model | BLIP Base |
| Model ID | `Salesforce/blip-image-captioning-base` |
| Framework | Hugging Face Transformers |
| Deep Learning | PyTorch |
| Task | Image-to-Text |

## 🛠️ Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- PyTorch
- Pillow (PIL)

## 📂 Project Structure

```text
ImageCaption-AI/
│
├── app.py
├── caption_engine.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/21vicky/ImageCaption-AI.git
cd ImageCaption-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The pretrained BLIP model will be downloaded automatically on its first run.

## 🔍 How It Works

1. Upload an image.
2. The BLIP processor converts the image into model inputs.
3. The pretrained BLIP model analyzes the visual content.
4. The model generates a natural-language caption.
5. View, copy, or download the generated caption.


flowchart TD
    A["🖼️ ImageCaption-AI"] --> B["📤 Upload Image"]
    B --> C["🧠 BLIP Processor"]
    C --> D["🤖 BLIP Base Model"]
    D --> E["✍️ Generate Caption"]
    E --> F["📋 Display Caption"]
    F --> G["📥 Copy Caption"]
    F --> H["💾 Download TXT"]

    I["⚙️ GitHub Actions CI"] --> J["📦 Checkout Repository"]
    J --> K["🐍 Setup Python 3.11"]
    K --> L["🔍 Python Syntax Check"]
    L --> M["📄 Requirements Check"]
    M --> N["✅ Workflow Complete"]

    style A fill:#2563eb,color:#fff
    style D fill:#7c3aed,color:#fff
    style N fill:#15803d,color:#fff

## 💡 Applications

- Accessibility and image descriptions.
- E-commerce product descriptions.
- Digital image organization.
- Content creation and social media.
- Image search and metadata generation.

## 📚 Concepts Learned

- Computer Vision
- Image-to-Text Generation
- Vision-Language Models
- Transformer Architecture
- Transfer Learning
- Deep Learning Inference

## 👨‍💻 Developer

**Vignesh U.**

GitHub: [@21vicky](https://github.com/21vicky)

---

⭐ If you find this project useful, consider giving the repository a star!

**Day 20 – 30 Days of AI Projects** 🚀