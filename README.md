# 🖼️ ImageCaption-AI

An AI-powered Image Captioning application that uses **Salesforce BLIP (Bootstrapping Language-Image Pre-training)** to understand images and generate natural-language descriptions.

## 🚀 Features

- 📤 Upload images in JPG, JPEG, PNG, and WEBP formats.
- 🤖 Generate AI-powered image captions.
- 🖼️ Preview uploaded images.
- 📋 Copy generated captions.
- 💾 Download captions as TXT files.
- 🎨 Interactive Streamlit interface with a modern dark theme.
- ⚡ GPU acceleration when CUDA is available.

## 🧠 AI Model

| Detail | Information |
|---|---|
| Model | BLIP Base |
| Model ID | `Salesforce/blip-image-captioning-base` |
| Framework | Hugging Face Transformers |
| Deep Learning | PyTorch |
| Task | Image-to-Text Generation |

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
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── caption_engine.py
├── requirements.txt
└── README.md
```

## 📸 Application Screenshots

### 🏠 Home Page
![ImageCaption AI Home](assets/home.png)

### 🤖 Generated Image Caption
![Generated Caption](assets/caption-result.png)

### 📥 Caption Results
![Caption Results](assets/results.png)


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

## 🧠 Project Workflow Mind Map

```mermaid
flowchart TD
    A["🖼️ ImageCaption-AI"] --> B["📤 Upload Image"]
    B --> C["🧠 BLIP Processor"]
    C --> D["🤖 BLIP Base Model"]
    D --> E["✍️ Generate Caption"]
    E --> F["📋 Display Caption"]
    F --> G["📥 Copy Caption"]
    F --> H["💾 Download TXT"]

    style A fill:#2563eb,color:#fff
    style D fill:#7c3aed,color:#fff
    style F fill:#0891b2,color:#fff
```

## ⚙️ GitHub Actions CI Workflow

This project includes a GitHub Actions workflow that automatically checks Python syntax and verifies the requirements file.

### Workflow Mind Map

```mermaid
flowchart TD
    A["🚀 GitHub Actions CI"] --> B{"Trigger Event"}
    B --> C["Push to main"]
    B --> D["Pull Request"]
    B --> E["Manual Trigger"]

    C --> F["📦 Checkout Repository"]
    D --> F
    E --> F

    F --> G["🐍 Setup Python 3.11"]
    G --> H["🔍 Python Syntax Check"]
    H --> I["📄 Requirements File Check"]
    I --> J["✅ Workflow Complete"]

    style A fill:#2563eb,color:#fff
    style H fill:#7c3aed,color:#fff
    style J fill:#15803d,color:#fff
```

### Automated Checks

- Repository checkout.
- Python 3.11 environment setup.
- Python syntax validation using `py_compile`.
- Verification that `requirements.txt` exists.

## 💡 Real-World Applications

- ♿ Accessibility and image descriptions.
- 🛒 E-commerce product descriptions.
- 🗂️ Digital image organization.
- 📱 Content creation and social media.
- 🔎 Image search and metadata generation.

## 📚 Concepts Learned

- Computer Vision
- Image-to-Text Generation
- Vision-Language Models
- Transformer Architecture
- Transfer Learning
- Deep Learning Inference
- Hugging Face Model Integration
- GitHub Actions and CI

## 👨‍💻 Developer

**Vignesh U.**

- GitHub: [@21vicky](https://github.com/21vicky)
- Repository: [ImageCaption-AI](https://github.com/21vicky/ImageCaption-AI)

---

⭐ If you find this project useful, consider giving the repository a star!

**Day 20 – 30 Days of AI Projects** 🚀