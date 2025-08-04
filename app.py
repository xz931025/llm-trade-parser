from fastapi import FastAPI, UploadFile, File
from file_reader import read_file_text
from llm_parser import parse_trade_text
import tempfile

app = FastAPI()

@app.post("/parse-trade")
async def parse_trade_file(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
        tmp.write(await file.read())
        filepath = tmp.name

    raw_text = read_file_text(filepath)
    result = parse_trade_text(raw_text)
    return {"result": result}
