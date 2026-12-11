DEFAULT_ROUTE='offline'
def fallback_chain(region):
    return {'us-east':['us-east','us','*'],'eu-west':['eu-west','eu','*']}.get(region,['*'])
