import os, psycopg2
from psycopg2.extras import RealDictCursor
from app.services.embeddings import embed_texts

ALLLOYDB_CONN = os.environ.get('ALLLOYDB_CONN')

def semantic_search(query_text: str, top_k=5):
    q_vec = embed_texts([query_text])[0]
    conn = psycopg2.connect(ALLLOYDB_CONN)
    cur = conn.cursor(cursor_factory=RealDictCursor)
    sql = """SELECT id, user_id, doc_type, text_content, 1 - (embedding <#> %s) AS similarity
             FROM documents ORDER BY embedding <#> %s LIMIT %s"""
    cur.execute(sql, (q_vec, q_vec, top_k))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows
