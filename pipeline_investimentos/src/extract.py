import pdfplumber
def extrair_texto(pdf):
    with pdfplumber.open(pdf) as p:
        return "\n".join(pg.extract_text() or "" for pg in p.pages)
