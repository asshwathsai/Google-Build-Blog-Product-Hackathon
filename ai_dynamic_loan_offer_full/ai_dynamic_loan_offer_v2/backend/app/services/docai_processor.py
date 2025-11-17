import os
from google.cloud import documentai_v1 as documentai
from google.api_core.client_options import ClientOptions

PROCESSOR_NAME = os.environ.get('DOCAI_PROCESSOR_NAME')  # full resource name
REGION = os.environ.get('REGION', 'us-central1')

def process_document_gcs(gcs_uri: str):
    if not PROCESSOR_NAME:
        raise RuntimeError('DOCAI_PROCESSOR_NAME is not set in env')
    client_options = ClientOptions(api_endpoint=f'{REGION}-documentai.googleapis.com')
    client = documentai.DocumentProcessorServiceClient(client_options=client_options)
    request = documentai.ProcessRequest(
        name=PROCESSOR_NAME,
        raw_document=None,
        gcs_document=documentai.GcsDocument(gcs_uri=gcs_uri, mime_type="application/pdf")
    )
    result = client.process_document(request=request)
    return result.document

def extract_text_and_tables(document):
    text = document.text or ''
    tables = []
    for page in document.pages:
        for table in page.tables:
            rows = []
            for r in table.header_rows + table.body_rows:
                cells = []
                for cell in r.cells:
                    cell_text = ''
                    for seg in cell.layout.text_anchor.text_segments:
                        start = seg.start_index if seg.start_index else 0
                        end = seg.end_index if seg.end_index else 0
                        cell_text += document.text[start:end]
                    cells.append(cell_text.strip())
                rows.append(cells)
            tables.append(rows)
    return {'text': text, 'tables': tables}
