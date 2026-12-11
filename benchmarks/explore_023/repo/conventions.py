def locale_chain(locale):
    parts=locale.replace('_','-').split('-')
    chain=['-'.join(parts[:i]) for i in range(len(parts),0,-1)]
    return list(dict.fromkeys(chain+['en']))
