# ============================================================
# FILE READER MODULE - file_reader.py
# Reads and extracts text from different file types
# Each function handles one type of file
# ============================================================

import os

def extract_text_from_file(file_path, filename):
    """
    Main function - decides which reader to use based on file type
    Returns extracted text as a string
    """
    # Get file extension (e.g., 'pdf', 'docx', 'txt')
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
    
    print(f"  Reading {ext} file: {filename}")
    
    try:
        if ext == 'txt':
            return read_txt_file(file_path)
        
        elif ext == 'pdf':
            return read_pdf_file(file_path)
        
        elif ext == 'docx':
            return read_docx_file(file_path)
        
        elif ext in ['jpg', 'jpeg', 'png']:
            return read_image_file(file_path)
        
        elif ext in ['pptx']:
            return read_pptx_file(file_path)
        
        elif ext in ['xlsx']:
            return read_xlsx_file(file_path)
        
        else:
            return f"File type '{ext}' - content not extractable"
    
    except Exception as e:
        # If any error occurs, return a message instead of crashing
        print(f"  Warning: Could not read {filename}: {str(e)}")
        return f"Could not extract text from this file. Error: {str(e)}"

# ============================================================
# INDIVIDUAL FILE READERS
# ============================================================

def read_txt_file(file_path):
    """Read plain text files (.txt)"""
    # Try different encodings in case of special characters
    for encoding in ['utf-8', 'latin-1', 'cp1252']:
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    return "Could not read text file (encoding issue)"

def read_pdf_file(file_path):
    """
    Read PDF files using PyMuPDF (fitz)
    PyMuPDF is simple and works well for most PDFs
    """
    try:
        import fitz  # PyMuPDF library
        
        text = ""
        # Open the PDF
        pdf_document = fitz.open(file_path)
        
        # Loop through each page
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            text += page.get_text()  # Extract text from page
            text += "\n"  # Add newline between pages
        
        pdf_document.close()
        return text.strip() or "PDF has no readable text (might be scanned image)"
    
    except ImportError:
        return "PyMuPDF not installed. Run: pip install pymupdf"
    except Exception as e:
        return f"Could not read PDF: {str(e)}"

def read_docx_file(file_path):
    """
    Read Word documents (.docx)
    python-docx library makes this very easy
    """
    try:
        from docx import Document
        
        doc = Document(file_path)
        text = ""
        
        # Each paragraph in the document
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        
        # Also read tables in the document
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
                text += "\n"
        
        return text.strip() or "DOCX file has no readable text"
    
    except ImportError:
        return "python-docx not installed. Run: pip install python-docx"
    except Exception as e:
        return f"Could not read DOCX: {str(e)}"

def read_image_file(file_path):
    """
    Read text from images using OCR (Optical Character Recognition)
    Uses pytesseract which wraps Tesseract OCR engine
    """
    try:
        from PIL import Image
        import pytesseract
        
        # Open the image
        image = Image.open(file_path)
        
        # Extract text using OCR
        # OCR reads text that appears visually in the image
        text = pytesseract.image_to_string(image)
        
        return text.strip() or "No text found in image (image may not contain text)"
    
    except ImportError:
        return "pytesseract or Pillow not installed. Run: pip install pytesseract pillow"
    except Exception as e:
        return f"Could not read image: {str(e)}"

def read_pptx_file(file_path):
    """
    Read PowerPoint presentations (.pptx)
    Extracts text from all slides
    """
    try:
        from pptx import Presentation
        
        prs = Presentation(file_path)
        text = ""
        
        # Loop through each slide
        for slide_num, slide in enumerate(prs.slides, 1):
            text += f"[Slide {slide_num}]\n"
            
            # Each shape on the slide (text boxes, titles, etc.)
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text += shape.text + "\n"
        
        return text.strip() or "No text found in presentation"
    
    except ImportError:
        return "python-pptx not installed. Run: pip install python-pptx"
    except Exception as e:
        return f"Could not read PPTX: {str(e)}"

def read_xlsx_file(file_path):
    """
    Read Excel spreadsheets (.xlsx)
    Extracts all cell values as text
    """
    try:
        import openpyxl
        
        workbook = openpyxl.load_workbook(file_path, data_only=True)
        text = ""
        
        # Loop through each sheet
        for sheet_name in workbook.sheetnames:
            sheet = workbook[sheet_name]
            text += f"[Sheet: {sheet_name}]\n"
            
            # Loop through each row and cell
            for row in sheet.iter_rows(values_only=True):
                row_text = []
                for cell in row:
                    if cell is not None:
                        row_text.append(str(cell))
                if row_text:
                    text += " | ".join(row_text) + "\n"
        
        return text.strip() or "No data found in spreadsheet"
    
    except ImportError:
        return "openpyxl not installed. Run: pip install openpyxl"
    except Exception as e:
        return f"Could not read XLSX: {str(e)}"
