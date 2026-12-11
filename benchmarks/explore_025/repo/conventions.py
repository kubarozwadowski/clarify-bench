import unicodedata
def normalize_search(text):
    return unicodedata.normalize('NFKC',text).casefold().strip()
def visible_document(row):
    return row.get('deleted_at') is None and row.get('published') is True
