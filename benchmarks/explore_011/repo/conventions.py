GRANTS={'reader':{'read'},'editor':{'read','write'},'owner':{'read','write','delete'}}
DENIES={'suspended':{'write','delete'},'readonly':{'write'}}
def role_rules(role):
    return GRANTS.get(role,set()),DENIES.get(role,set())
