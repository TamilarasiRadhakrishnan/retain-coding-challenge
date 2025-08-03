def save_url(store, code, url, created_at):
    store[code] = {
        "url": url,
        "clicks": 0,
        "created_at": created_at
    }

def get_url_data(store, code):
    return store.get(code)

def increment_click(store, code):
    if code in store:
        store[code]["clicks"] += 1
