DEFAULTS={'search':True,'export':False}
def feature_default(name):
    return DEFAULTS.get(name,False)
