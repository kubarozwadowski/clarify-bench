MIN_TIMEOUT=0
MAX_TIMEOUT=300
def service_default(service):
    return 60 if service=='batch' else 15
