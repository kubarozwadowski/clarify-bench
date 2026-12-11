def error_status(kind):
    return {'missing':404,'conflict':409}[kind]
def error_body(kind,resource,key):
    return {'error':{'kind':kind,'resource':resource,'key':str(key)}}
