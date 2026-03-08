import time
from threading import Lock

class SimpleTTLCache:
    def __init__(self, ttl_seconds: int = 300):
        self.ttl = ttl_seconds
        self.store = {}
        self.lock = Lock()

    def get(self, key):
        with self.lock:
            entry = self.store.get(key)
            if entry:
                value, timestamp = entry
                if time.time() - timestamp < self.ttl:
                    return value
                else:
                    # Expired
                    del self.store[key]
            return None

    def set(self, key, value):
        with self.lock:
            self.store[key] = (value, time.time())

# Global cache instance for extract endpoint
extract_cache = SimpleTTLCache(ttl_seconds=300)  # 5 minutes
