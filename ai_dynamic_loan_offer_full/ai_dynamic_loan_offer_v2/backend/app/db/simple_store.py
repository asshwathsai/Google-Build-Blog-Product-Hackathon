import os, json
STORE_FILE = os.path.join(os.path.dirname(__file__), '..', '..', 'storage', 'store.json')

class SimpleStore:
    def __init__(self):
        os.makedirs(os.path.dirname(STORE_FILE), exist_ok=True)
        if not os.path.exists(STORE_FILE):
            with open(STORE_FILE, 'w') as f:
                json.dump({}, f)
    def _load(self):
        with open(STORE_FILE, 'r') as f:
            return json.load(f)
    def _save(self, data):
        with open(STORE_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    def save_app(self, app_id, payload):
        data = self._load()
        rec = data.get(app_id, {})
        rec.update(payload)
        data[app_id] = rec
        self._save(data)
    def get_app(self, app_id):
        data = self._load()
        return data.get(app_id)
