Include rows only when retryable(status, attempts) is true and next_at <= now. Sort by next_at then id. Input rows contain id, status, attempts, next_at. Keep a deep copy of each full record.
