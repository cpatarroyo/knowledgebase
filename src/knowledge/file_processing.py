from fastapi import UploadFile, File
from hashlib import sha256
from os import getenv, walk
from dotenv import load_dotenv
from itertools import repeat
import psycopg
import ollama
import pymupdf

load_dotenv()

PG_CONN_STRING = f"dbname=knowledge user=knowledge_agent password={getenv("PG_USER_PW")}"

def text_from_pdf(file_content: bytes) -> str:
    document = pymupdf.open(stream = file_content, filetype = 'pdf')

    doc_text = ''
    for page in document:
        doc_text += page.get_text()
    
    return doc_text

def doc_preprocess(collection: str, path: str, name: str) -> None:
    """Preprocess each file"""

    with open(path,'rb') as doc:
        file = doc.read()

    file_id = sha256(file).hexdigest()

    try:
        if path.endswith('pdf'):
            file_text = text_from_pdf(file)
        else:
            pass
    except Exception as e:
        print(f'There was an error: {e}')
        return None
    
    chunks = file_text.split('\n\n')
    
    if len(chunks) < 5:
        chunks = file_text.split('.\n')

    embedded = ollama.embed(model='qwen3-embedding:0.6b', input = chunks)

    with psycopg.connect(PG_CONN_STRING) as connection:
        cursor = connection.cursor()

        try:
            cursor.execute("INSERT INTO documents(doc_id, name, collection, text) VALUES(%s, %s, %s, %s);", (file_id, name, collection, file_text))
        except Exception as e:
            print(f"There was an error inserting the documents: {e}")
            return None
        
        embed_list = zip(repeat(file_id), chunks, embedded['embeddings'])
        try:
            cursor.executemany("INSERT INTO snippets(doc_id, chunk, embedding) VALUES(%s, %s, %s);", (embed_list))
        except Exception as e:
            print(f"There was an error with the snippets: {e}")
    
if __name__ == '__main__':
    with open("files/10.1002@9781119487845.ch5.pdf",'rb') as doc:
        file = doc.read()

    doc_preprocess('Microalgas', path="files/10.1002@9781119487845.ch5.pdf", name='articulo1')