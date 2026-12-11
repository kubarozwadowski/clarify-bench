PRIORITY={'blocked':0,'ready':1,'waiting':2}
def status_priority(status):
    return PRIORITY.get(status,3)
