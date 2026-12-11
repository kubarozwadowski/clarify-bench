from urllib.parse import quote
def tag_prefix():
    return 'cache:v4'
def escape_tag(value):
    return quote(value,safe='')
