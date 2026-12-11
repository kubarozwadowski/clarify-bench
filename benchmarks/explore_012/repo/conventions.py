def split_address(email):
    if email!=email.strip() or email.count('@')!=1: raise ValueError('email')
    local,domain=email.split('@')
    if not local or not domain: raise ValueError('email')
    return local,domain
def normalize_domain(domain):
    return domain.encode('idna').decode('ascii').lower()
