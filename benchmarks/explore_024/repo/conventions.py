def exportable_field(key):
    return not key.startswith('_') and key not in {'password','secret'}
