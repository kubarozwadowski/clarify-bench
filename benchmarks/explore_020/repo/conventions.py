import hashlib
def frame(value):
    return str(len(value.encode('utf-8')))+':'+value
def digest(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()
