INTERNAL_FIELDS={'debug','trace_id'}
def canonical_id(value):
    return str(value).removeprefix('evt_').zfill(6)
