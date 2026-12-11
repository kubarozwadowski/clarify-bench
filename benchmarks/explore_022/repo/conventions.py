def retryable(status,attempts):
    return status in (408,429,502,503,504) and attempts<4
