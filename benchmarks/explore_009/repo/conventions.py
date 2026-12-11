def is_live(row,now):
    return row.get('deleted_at') is None and (row.get('expires_at') is None or now<row['expires_at'])
