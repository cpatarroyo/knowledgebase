from fastapi import UploadFile, File
from hashlib import sha256
from psycopg.errors import UniqueViolation
import ollama
import psycopg
import pymupdf

def text_from_pdf(file_content: bytes) -> str:
    document = pymupdf.open(stream = file_content, file_type = 'pdf')

    doc_text = ''
    for page in document:
        doc_text += page.get_text().encode('utf-8')
    
    return doc_text

async def doc_preprocess(collection: list[str], files: list[UploadFile] = File(...)) -> None:
    """Preprocess the files"""

    for file, collect in zip(files,collection):

        file_contents = file.read()

        file_id = sha256(file_contents).hexdigest()

        try:
            if file.filename.endswith('pdf'):
                file_text = text_from_pdf(file_contents)
            else:
                pass
        except Exception as e:
            print(f'There was an error: {e}')
        
        chunks = file_text.split('\n\n')

        embedded = ollama.embed(model='qwen3-embedding:0.6b', input = chunks)

        with psycopg.connect("dbase=knowledge user=server passwd=Test") as connection:
            cursor = connection.cursor()

            try:
                cursor.execute("INSERT INTO documents")
