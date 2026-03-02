# 🔄 Universal File Converter — Web Application

> A modern, secure, high-performance web application to convert PDF, Word, Image files instantly. Built with Django + Tailwind CSS. No signup required.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-4.2+-green?logo=django&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.x-38BDF8?logo=tailwindcss&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Production_Ready-brightgreen)

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Live Demo](#-live-demo)
- [Features](#-features)
- [Supported Conversions](#-supported-conversions)
- [Screenshots](#-screenshots)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [User Manual](#-user-manual)
- [API Documentation](#-api-documentation)
- [Security](#-security)
- [Performance](#-performance)
- [Deployment](#-deployment)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

**Universal File Converter** is a free, open-source web application that lets anyone convert files between popular formats — PDF, Word (.docx), JPG, PNG, and plain text — directly from their browser. It features a beautiful, modern UI with dark mode, drag-and-drop uploads, real-time progress tracking, and automatic file cleanup for privacy.

### Why This Tool?

| Problem | Our Solution |
|---------|-------------|
| Other converters add watermarks | ✅ Zero watermarks, ever |
| Require accounts & subscriptions | ✅ No signup needed |
| Slow & bloated with ads | ✅ Lightning fast, clean UI |
| Privacy concerns | ✅ Files auto-deleted in 30 minutes |
| Not mobile-friendly | ✅ Fully responsive on all devices |

---

## 🚀 Live Demo

Run the app locally and open:

```
http://127.0.0.1:8000
```

---

## ✨ Features

### 🔄 File Conversion (15+ Tools)

| # | Conversion | Description |
|---|-----------|-------------|
| 1 | PDF → Word (.docx) | Extract text from PDF into an editable Word document |
| 2 | PDF → JPG | Convert each PDF page to a high-quality JPG image |
| 3 | PDF → PNG | Convert each PDF page to a PNG image |
| 4 | PDF → Text (.txt) | Extract all text from a PDF document |
| 5 | JPG → PDF | Convert a JPG image into a PDF document |
| 6 | PNG → PDF | Convert a PNG image into a PDF document |
| 7 | JPG → PNG | Convert JPG images to PNG format |
| 8 | PNG → JPG | Convert PNG images to JPG format |
| 9 | Word → PDF | Convert Word (.docx) documents to PDF |
| 10 | Text → PDF | Convert plain text (.txt) files to PDF |
| 11 | Merge PDFs | Combine multiple PDF files into one |
| 12 | Split PDF | Split a PDF into individual pages |
| 13 | Compress PDF | Reduce PDF file size |
| 14 | Watermark PDF | Add custom text watermark to every page |

### 🎨 UI/UX Features

- **🌙 Dark / Light Mode** — Toggle with one click; preference saved automatically
- **📁 Drag & Drop Upload** — Simply drag files into the upload area
- **📊 Real-Time Progress Bar** — Animated progress indicator during conversion
- **📥 Instant Download** — One-click download after conversion completes
- **🔔 Toast Notifications** — Success, error, and warning alerts
- **📱 Fully Responsive** — Works on desktop, tablet, and mobile
- **✨ Glassmorphism Design** — Modern frosted-glass card effects
- **🎬 Smooth Animations** — Float, slide-up, fade-in, hover effects
- **🏷️ Categorized Tools** — Tools organized by PDF, Image, Document, and PDF Tools
- **🗂️ File Preview** — See file name, size, and icon before converting
- **🧹 Clear / Remove Files** — Remove individual files or clear all
- **🔗 Breadcrumb Navigation** — Always know where you are
- **🎨 Gradient Color Scheme** — Blue → Purple → Pink modern palette
- **📄 SEO Optimized** — Meta tags, Open Graph, semantic HTML

### 🔒 Security Features

- **File Type Validation** — Only allowed formats accepted
- **File Size Limit** — Maximum 50MB per file
- **Auto-Delete** — All files permanently deleted after 30 minutes
- **CSRF Protection** — Django built-in CSRF middleware
- **Secure File Handling** — Files processed server-side, never exposed
- **IP Logging** — Track conversion requests (optional)
- **No Data Retention** — We don't store or analyze your files

### ⚡ Performance Features

- **Fast Processing** — Optimized conversion engines
- **Compressed Output** — Efficient file output
- **Efficient Memory Usage** — Stream-based file handling
- **Minimal Dependencies** — Only essential packages installed
- **CDN-Loaded Frontend** — Tailwind CSS & Alpine.js from CDN

---

## 📋 Supported Conversions

### Input → Output Matrix

| Input Format | Output Formats |
|-------------|---------------|
| PDF (.pdf) | Word (.docx), JPG, PNG, Text (.txt) |
| JPG (.jpg, .jpeg) | PDF, PNG |
| PNG (.png) | PDF, JPG |
| Word (.docx) | PDF |
| Text (.txt) | PDF |
| Multiple PDFs | Single Merged PDF |

### Supported File Extensions

```
.pdf  .docx  .doc  .txt  .rtf
.jpg  .jpeg  .png  .bmp  .gif  .tiff  .webp
.xlsx  .xls  .csv
```

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.10+, Django 4.2+ |
| **Frontend** | HTML5, Tailwind CSS 3.x, Alpine.js 3.x |
| **PDF Processing** | PyPDF2, ReportLab |
| **Image Processing** | Pillow (PIL) |
| **Word Processing** | python-docx |
| **Database** | SQLite (default), PostgreSQL (production) |
| **Fonts** | Google Fonts (Inter) |

### Python Packages

| Package | Purpose |
|---------|---------|
| `django` | Web framework |
| `PyPDF2` | PDF reading, merging, splitting, compressing, watermarking |
| `Pillow` | Image conversion, compression, format changes |
| `python-docx` | Word document reading and creation |
| `reportlab` | PDF creation from text and Word content |

---

## 📁 Project Structure

```
Universal File Converter Web/
│
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── db.sqlite3                   # SQLite database
│
├── fileconverter/               # Django project configuration
│   ├── __init__.py
│   ├── settings.py              # All settings (DB, media, security)
│   ├── urls.py                  # Root URL routing
│   └── wsgi.py                  # WSGI entry point
│
├── converter/                   # Main converter application
│   ├── __init__.py
│   ├── apps.py                  # App configuration
│   ├── admin.py                 # Admin panel registration
│   ├── models.py                # ConversionTask model
│   ├── views.py                 # Page views + API endpoints
│   ├── urls.py                  # App URL patterns
│   ├── migrations/              # Database migrations
│   │   └── 0001_initial.py
│   └── utils/                   # Conversion utilities
│       ├── __init__.py
│       ├── pdf_utils.py         # PDF conversions (to Word, Image, Text, merge, split, compress, watermark)
│       ├── image_utils.py       # Image conversions (JPG↔PNG, Image→PDF)
│       ├── document_utils.py    # Document conversions (Word→PDF, Text→PDF)
│       └── helpers.py           # Validation, file utilities, conversion map
│
├── templates/                   # HTML templates
│   ├── base.html                # Base layout (nav, footer, dark mode, notifications)
│   ├── home.html                # Landing page with hero & tools grid
│   ├── convert.html             # Converter page (drag-drop, progress, download)
│   ├── features.html            # Features showcase page
│   └── about.html               # About page
│
├── static/                      # Static files
│   └── style.css
│
└── media/                       # Uploaded & converted files
    ├── uploads/                 # Temporary uploaded files
    └── conversions/             # Converted output files
```

---

## 🚀 Installation & Setup

### Prerequisites

- **Python 3.10 or higher** — [Download Python](https://www.python.org/downloads/)
- **pip** — Python package manager (comes with Python)
- **Git** (optional) — For cloning the repository

### Step-by-Step Installation

#### 1. Clone or Download the Project

```bash
# Clone from repository
git clone https://github.com/yourusername/universal-file-converter.git
cd universal-file-converter

# Or if you already have the folder, navigate to it:
cd "Universal File Converter Web"
```

#### 2. Create a Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Django
- PyPDF2
- Pillow
- python-docx
- reportlab

#### 4. Run Database Migrations

```bash
python manage.py makemigrations converter
python manage.py migrate
```

#### 5. Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

#### 6. Start the Development Server

```bash
python manage.py runserver 8000
```

#### 7. Open in Browser

```
http://127.0.0.1:8000
```

🎉 **That's it! The app is running.**

---

## 📘 User Manual

### For Regular Users (No Technical Knowledge Needed)

---

### 🏠 Home Page

When you open the app, you'll see:

1. **Hero Section** — A beautiful welcome banner at the top
2. **Tools Grid** — All available conversion tools organized by category:
   - 📄 **PDF Conversions** — PDF to Word, PDF to JPG, PDF to PNG, PDF to Text
   - 🖼 **Image Conversions** — JPG to PDF, PNG to PDF, JPG to PNG, PNG to JPG
   - 📝 **Document Conversions** — Word to PDF, Text to PDF
   - 🛠 **PDF Tools** — Merge, Split, Compress, Watermark

3. **Click any tool card** to go to that converter.

---

### 📄 How to Convert a File

#### Step 1: Choose a Tool
- From the home page, click the conversion tool you need
- Example: Click **"PDF to Word"** to convert a PDF to a Word document

#### Step 2: Upload Your File
You have **two ways** to upload:

- **Drag & Drop** — Drag your file from your computer and drop it on the upload area
- **Click to Browse** — Click the upload area, then select your file from the file picker

#### Step 3: Review Your File
After uploading, you'll see:
- ✅ File name
- ✅ File size
- ✅ File type icon
- ❌ Remove button (to remove a file)
- 🗑️ Clear button (to remove all files)

#### Step 4: Click "Convert Now"
- Click the big blue **"Convert Now"** button
- A **progress bar** will show the conversion status
- Wait a few seconds for the conversion to complete

#### Step 5: Download Your File
- When done, a green **"Download File"** button appears
- Click it to download your converted file
- The output file size is displayed

#### Step 6: Convert Another File
- Click **"Convert Another File"** to start over

---

### 📎 How to Merge PDFs

1. Go to **Merge PDFs** tool
2. Upload **multiple PDF files** (drag multiple files or select them)
3. Click **"Convert Now"**
4. Download the single merged PDF

---

### ✂️ How to Split a PDF

1. Go to **Split PDF** tool
2. Upload **one PDF file**
3. Click **"Convert Now"**
4. Download a **ZIP file** containing individual pages

---

### 📦 How to Compress a PDF

1. Go to **Compress PDF** tool
2. Upload your PDF
3. Click **"Convert Now"**
4. Download the smaller PDF file

---

### 💧 How to Add a Watermark

1. Go to **Watermark PDF** tool
2. Upload your PDF
3. **Type your watermark text** in the text field (default: "CONFIDENTIAL")
4. Click **"Convert Now"**
5. Download the watermarked PDF

---

### 🌙 How to Switch Dark/Light Mode

- Click the **sun/moon icon** in the top-right of the navigation bar
- ☀️ Sun icon = Switch to Dark Mode
- 🌙 Moon icon = Switch to Light Mode
- Your preference is **saved automatically**

---

### 📱 Using on Mobile

The app works perfectly on phones and tablets:
- All buttons and cards resize for small screens
- Drag & drop works on supported mobile browsers
- The navigation collapses into a hamburger menu (☰)

---

### ⚠️ File Limits

| Limit | Value |
|-------|-------|
| Maximum file size | **50 MB** |
| Supported input types | PDF, DOCX, TXT, JPG, JPEG, PNG, BMP, GIF, WEBP, TIFF |
| File auto-deletion | **30 minutes** after processing |
| Multiple files | Supported for Merge PDF and image-to-PDF |

---

### 🔔 Notifications

The app shows **toast notifications** in the top-right corner:
- ✅ **Green** — Success (file selected, conversion complete)
- ❌ **Red** — Error (file too large, conversion failed)
- ⚠️ **Yellow** — Warning
- ℹ️ **Blue** — Info

---

### ❓ Common Questions

**Q: Do I need to create an account?**
> No. The app is 100% free with no signup required.

**Q: Are my files safe?**
> Yes. Files are processed securely on the server and automatically deleted within 30 minutes.

**Q: Is there a watermark on converted files?**
> No. We never add watermarks to your output files.

**Q: What happens if conversion fails?**
> An error message will appear. Click "Try Again" to start over. Common causes: corrupted file, unsupported format, or file too large.

**Q: Can I convert multiple files at once?**
> Yes, for Merge PDF and Image-to-PDF tools. Select multiple files when uploading.

**Q: Does it work offline?**
> No. The app requires an internet connection for Tailwind CSS and Alpine.js CDN resources. However, you can modify it to bundle these locally.

---

## 🔌 API Documentation

The app provides REST API endpoints for programmatic use.

### Base URL

```
http://127.0.0.1:8000/api/
```

### Endpoints

---

#### `POST /api/convert/`

Convert a file.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `file` | File | ✅ | The file(s) to convert |
| `conversion_type` | String | ✅ | Conversion type ID (see below) |
| `watermark_text` | String | ❌ | Text for watermark (only for `watermark-pdf`) |

**Conversion Type IDs:**

```
pdf-to-word     pdf-to-jpg      pdf-to-png      pdf-to-text
jpg-to-pdf      png-to-pdf      jpg-to-png      png-to-jpg
word-to-pdf     text-to-pdf     merge-pdf       split-pdf
compress-pdf    watermark-pdf
```

**Success Response (200):**

```json
{
    "success": true,
    "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "filename": "document_abc12345.docx",
    "file_size": "1.2 MB",
    "download_url": "/api/download/a1b2c3d4-e5f6-7890-abcd-ef1234567890/",
    "message": "Conversion completed successfully!"
}
```

**Error Response (400/500):**

```json
{
    "success": false,
    "error": "File size exceeds maximum limit of 50MB"
}
```

---

#### `GET /api/status/<task_id>/`

Check conversion status.

**Response:**

```json
{
    "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "status": "completed",
    "filename": "document.pdf",
    "conversion_type": "pdf-to-word",
    "completed_at": "2026-03-02 15:42:00",
    "error": "",
    "download_url": "/api/download/a1b2c3d4-e5f6-7890-abcd-ef1234567890/"
}
```

---

#### `GET /api/download/<task_id>/`

Download the converted file.

**Response:** Binary file download with appropriate content-type header.

---

### API Usage Examples

#### cURL — Convert PDF to Word

```bash
curl -X POST http://127.0.0.1:8000/api/convert/ \
  -F "file=@document.pdf" \
  -F "conversion_type=pdf-to-word"
```

#### cURL — Merge PDFs

```bash
curl -X POST http://127.0.0.1:8000/api/convert/ \
  -F "file=@file1.pdf" \
  -F "file=@file2.pdf" \
  -F "conversion_type=merge-pdf"
```

#### cURL — Watermark PDF

```bash
curl -X POST http://127.0.0.1:8000/api/convert/ \
  -F "file=@document.pdf" \
  -F "conversion_type=watermark-pdf" \
  -F "watermark_text=DRAFT"
```

#### Python — Convert Image to PDF

```python
import requests

url = "http://127.0.0.1:8000/api/convert/"
files = {"file": open("photo.jpg", "rb")}
data = {"conversion_type": "jpg-to-pdf"}

response = requests.post(url, files=files, data=data)
result = response.json()

if result["success"]:
    # Download the file
    download = requests.get(f"http://127.0.0.1:8000{result['download_url']}")
    with open("photo.pdf", "wb") as f:
        f.write(download.content)
    print("Conversion successful!")
```

#### JavaScript (Fetch API)

```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);
formData.append('conversion_type', 'pdf-to-jpg');

const response = await fetch('/api/convert/', {
    method: 'POST',
    body: formData,
});

const data = await response.json();
if (data.success) {
    window.location.href = data.download_url;
}
```

---

## 🔒 Security

| Feature | Implementation |
|---------|---------------|
| File Type Validation | Server-side extension checking against whitelist |
| File Size Limit | 50MB maximum enforced server-side |
| Auto-Delete | Files removed from disk after 30 minutes |
| CSRF Protection | Django CSRF middleware enabled |
| Input Sanitization | All filenames sanitized before processing |
| No Data Retention | Files are never permanently stored |
| Secure Headers | Django security middleware (XSS, clickjacking protection) |
| IP Logging | Client IP recorded for rate-limiting (optional) |

---

## ⚡ Performance

| Optimization | Detail |
|-------------|--------|
| Fast Processing | Optimized libraries (PyPDF2, Pillow) |
| Minimal Memory | Stream-based file handling for large files |
| CDN Resources | Tailwind CSS & Alpine.js loaded from CDN |
| Compressed Output | PDF compression reduces output size |
| Clean Temp Files | Uploaded files deleted immediately after conversion |
| Lightweight DB | SQLite for zero-config setup |

---

## 🌐 Deployment

### Option 1: Railway (Recommended)

1. Push code to GitHub
2. Connect to [Railway](https://railway.app)
3. Add environment variables:
   ```
   SECRET_KEY=your-production-secret-key
   DEBUG=False
   ALLOWED_HOSTS=your-domain.railway.app
   ```
4. Deploy

### Option 2: Vercel (Frontend) + Railway (Backend)

1. Separate static frontend and Django API
2. Deploy frontend to Vercel
3. Deploy backend to Railway

### Option 3: AWS / VPS

```bash
# Install gunicorn for production
pip install gunicorn

# Run with gunicorn
gunicorn fileconverter.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

### Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Generate a strong `SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Use PostgreSQL instead of SQLite
- [ ] Set up HTTPS (SSL certificate)
- [ ] Configure static file serving (WhiteNoise or Nginx)
- [ ] Set up a process manager (systemd, supervisor)
- [ ] Enable logging

---

## 🔧 Troubleshooting

### Common Issues

| Issue | Solution |
|-------|---------|
| `ModuleNotFoundError: No module named 'django'` | Run `pip install -r requirements.txt` |
| `TemplateDoesNotExist` | Make sure `templates/` folder is at project root |
| Port 8000 already in use | Use `python manage.py runserver 8001` |
| File upload fails | Check file is under 50MB and correct format |
| PDF to image blank output | Install `pdf2image` and Poppler for better results |
| Migration errors | Delete `db.sqlite3` and re-run `python manage.py migrate` |
| Static files not loading | Run `python manage.py collectstatic` |
| Dark mode not saving | Clear browser localStorage and try again |

### Enhanced PDF-to-Image Quality

For better PDF-to-image conversion, optionally install:

```bash
pip install pdf2image PyMuPDF
```

And install [Poppler](https://poppler.freedesktop.org/) for your OS:
- **Windows:** Download from [poppler-windows](https://github.com/oschwartz10612/poppler-windows/releases)
- **macOS:** `brew install poppler`
- **Linux:** `sudo apt install poppler-utils`

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/my-feature`
3. **Commit** your changes: `git commit -m "Add amazing feature"`
4. **Push** to your branch: `git push origin feature/my-feature`
5. **Open** a Pull Request

### Ideas for Contribution

- [ ] OCR support using Tesseract
- [ ] Excel to PDF conversion
- [ ] User account system
- [ ] Celery background task queue
- [ ] AWS S3 file storage
- [ ] Multi-language support (i18n)
- [ ] Google AdSense integration
- [ ] Download usage limits
- [ ] AI-based text extraction
- [ ] Real-time file preview (before conversion)

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 Universal File Converter

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 💖 Acknowledgments

- [Django](https://www.djangoproject.com/) — The web framework for perfectionists
- [Tailwind CSS](https://tailwindcss.com/) — Utility-first CSS framework
- [Alpine.js](https://alpinejs.dev/) — Lightweight JS framework
- [PyPDF2](https://pypdf2.readthedocs.io/) — PDF manipulation library
- [Pillow](https://pillow.readthedocs.io/) — Image processing library
- [python-docx](https://python-docx.readthedocs.io/) — Word document library
- [ReportLab](https://www.reportlab.com/) — PDF generation library

---

<div align="center">

### ⭐ Star this project if you find it useful!

**Built with ❤️ for everyone who needs to convert files**

[🏠 Home](http://127.0.0.1:8000) · [✨ Features](http://127.0.0.1:8000/features/) · [ℹ️ About](http://127.0.0.1:8000/about/)

</div>
