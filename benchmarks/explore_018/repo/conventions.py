RESTRICTED={'token','email','ip'}
def field_class(key):
    return 'restricted' if key.casefold() in RESTRICTED else 'public'
