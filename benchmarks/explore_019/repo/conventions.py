import unicodedata
def normalize_label(label):
    return unicodedata.normalize('NFKC',label).strip().casefold()
