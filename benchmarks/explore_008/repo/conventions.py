from urllib.parse import quote
def storage_namespace():
    return 'v3'
def encode_component(value):
    return quote(value,safe='')
