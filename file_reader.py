import pdfplumber
import pandas as pd

def read_pdf_text(filepath: str) -> str:
    with pdfplumber.open(filepath) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)

def read_csv_text(filepath: str) -> str:
    df = pd.read_csv(filepath)
    return df.to_string(index=False)

def read_excel_text(filepath: str) -> str:
    df = pd.read_excel(filepath)
    return df.to_string(index=False)

def read_file_text(filepath: str) -> str:
    if filepath.endswith(".pdf"):
        return read_pdf_text(filepath)
    elif filepath.endswith(".csv"):
        return read_csv_text(filepath)
    elif filepath.endswith(".xlsx"):
        return read_excel_text(filepath)
    else:
        raise ValueError("不支持的文件类型")
