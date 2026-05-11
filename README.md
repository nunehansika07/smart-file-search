# 🔍 Smart File Search — B.Tech Project
## Complete Setup Guide for Beginners

---

## 📋 What This Project Does

Smart File Search is a web app that:
- ✅ Lets you **upload files** (PDF, DOCX, TXT, Images, PPTX, XLSX)
- ✅ Automatically **reads the content** of each file
- ✅ **Categorizes** files (Documents, Images, etc.)
- ✅ Lets you **search by keyword** — even finds words INSIDE files
- ✅ Shows **file details**, lets you download & delete files

---

## 🛠️ Technologies Used

| Layer       | Technology          | Why?                          |
|-------------|---------------------|-------------------------------|
| Frontend    | HTML + CSS + JS     | Basic web pages               |
| UI Library  | Bootstrap 5         | Makes pages look good fast    |
| Backend     | Python Flask        | Simple Python web server      |
| Database    | SQLite              | No-install, file-based DB     |
| File Reading| PyMuPDF, python-docx| Read PDF, Word files          |
| OCR         | Tesseract + Pillow  | Read text from images         |

---

## 📁 Project Structure

```
smart_file_search/
│
├── app.py              ← Main Flask application (backend logic)
├── database.py         ← Database setup and connection
├── file_reader.py      ← Reads text from different file types
├── requirements.txt    ← Python library list
├── README.md           ← This file!
│
├── templates/          ← HTML pages
│   ├── base.html       ← Common layout (navbar, footer)
│   ├── home.html       ← Home page
│   ├── upload.html     ← Upload page
│   ├── search.html     ← Search page
│   └── dashboard.html  ← File management page
│
├── static/             ← CSS, JS, Images
│   ├── css/style.css   ← Custom styling
│   └── js/
│       ├── main.js     ← Common functions
│       ├── upload.js   ← Upload page logic
│       ├── search.js   ← Search page logic
│       └── dashboard.js← Dashboard logic
│
├── uploads/            ← Where uploaded files are stored
└── instance/
    └── files.db        ← SQLite database (auto-created)
```

---

## 🚀 Step-by-Step Setup

### Step 1: Install Python
Download Python 3.10+ from https://python.org
✅ During install, check "Add Python to PATH"

### Step 2: Install Tesseract OCR (for image reading)

**Windows:**
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install it (default path is fine)
3. Add `C:\Program Files\Tesseract-OCR\` to your System PATH

**macOS:**
```bash
brew install tesseract
```

**Linux/Ubuntu:**
```bash
sudo apt install tesseract-ocr
```

### Step 3: Download the Project
Put the project folder somewhere on your computer.
Open a terminal/command prompt and go to the folder:
```bash
cd path/to/smart_file_search
```

### Step 4: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

### Step 5: Install Python Libraries
```bash
pip install -r requirements.txt
```
This will download and install all required libraries. Takes 1-3 minutes.

### Step 6: Run the Application
```bash
python app.py
```

You should see:
```
==================================================
  Smart File Search is running!
  Open: http://127.0.0.1:5000
==================================================
```

### Step 7: Open in Browser
Open your browser and go to:
**http://127.0.0.1:5000**

🎉 **Your app is running!**

---

## 🎯 How to Use the App

### 1. Upload Files
- Click **"Upload"** in the navbar
- Drag & drop files OR click "Browse Files"
- Select one or multiple files
- Click "Upload All Files"
- The app will scan and categorize them automatically!

### 2. Search Files
- Click **"Search"** in the navbar
- Type any keyword (e.g., "machine learning", "invoice", "name")
- Results show matching files — even if keyword is INSIDE the file!
- Matched keyword is highlighted in yellow

### 3. Manage Files
- Click **"Dashboard"** in the navbar
- See all files with details
- Filter by category (Documents, Images, etc.)
- Download, view details, or delete files

---

## 🔧 Common Problems & Solutions

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: flask` | Run `pip install flask` |
| `ModuleNotFoundError: fitz` | Run `pip install pymupdf` |
| OCR not working | Make sure Tesseract is installed and in PATH |
| Port already in use | Change `app.run(port=5001)` in app.py |
| Database error | Delete `instance/files.db` and restart |

---

## 📖 How to Explain in Project Presentation

### Architecture (How it works):
```
User Browser ──→ Flask Backend ──→ SQLite Database
                      │
                 File Reader Module
                (PDF/DOCX/TXT/OCR)
```

### Key Points to Mention:
1. **Flask** handles HTTP requests (what happens when you click buttons)
2. **SQLite** stores file info without needing a database server
3. **File Reader** extracts text using different libraries per file type
4. **Search** uses SQL LIKE query to find keywords in filenames and content
5. **Categories** are assigned automatically based on file extension

### Code Flow for Upload:
```
User selects file → JavaScript sends to /upload_file → 
Flask saves file → file_reader.py reads content → 
Saved to SQLite DB → User sees success message
```

### Code Flow for Search:
```
User types keyword → JavaScript calls /search_files →
Flask runs SQL query (LIKE %keyword%) →
Results returned with snippets → JS highlights keyword → 
User sees matching files
```

---

## 👥 Team Roles for Project Presentation

- **Frontend Developer**: HTML/CSS/Bootstrap pages (templates/ folder)
- **Backend Developer**: Flask routes in app.py
- **Database Manager**: database.py and SQLite setup
- **ML/File Processing**: file_reader.py — OCR and text extraction

---

## 📊 Features Completed

- [x] File Upload (multiple files)
- [x] Drag and Drop upload
- [x] PDF text extraction
- [x] DOCX text extraction
- [x] TXT file reading
- [x] Image OCR (Tesseract)
- [x] PPTX text extraction
- [x] XLSX text extraction
- [x] Auto categorization
- [x] SQLite database storage
- [x] Smart keyword search
- [x] Keyword highlighting in results
- [x] File details view
- [x] File download
- [x] File delete
- [x] Responsive design (works on mobile)
- [x] Dashboard with category filters

---

*Built with ❤️ for B.Tech 1st Year Computer Science Project*
