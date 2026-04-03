from tenacity import retry ,stop_after_attempt, wait_fixed
def retry_test():
    return retry(stop=stop_after_attempt(2), wait=wait_fixed(2))