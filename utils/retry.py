def retry(fn, retries=2):
    for _ in range(retries):
        result = fn()
        if result:
            return result
    return None