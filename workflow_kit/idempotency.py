import hashlib, json, sqlite3, time

class IdempotencyLedger:
    def __init__(self, db_path: str = ':memory:'):
        self.con = sqlite3.connect(db_path)
        self.con.execute('CREATE TABLE IF NOT EXISTS ops(key TEXT PRIMARY KEY, state TEXT NOT NULL, payload TEXT, receipt TEXT, error TEXT, updated REAL)')
        self.con.commit()

    @staticmethod
    def make_key(tenant: str, action: str, resource_id: str, revision: int = 1) -> str:
        raw = f'{tenant}:{action}:{resource_id}:v{revision}'
        return hashlib.sha256(raw.encode('utf-8')).hexdigest()[:32]

    def reserve(self, key: str, payload: dict) -> bool:
        cur = self.con.execute('INSERT OR IGNORE INTO ops(key, state, payload, updated) VALUES(?,?,?,?)', (key, 'reserved', json.dumps(payload, sort_keys=True), time.time()))
        self.con.commit()
        return cur.rowcount == 1

    def can_execute(self, key: str) -> bool:
        row = self.con.execute('SELECT state FROM ops WHERE key=?', (key,)).fetchone()
        return row is None

    def mark_uncertain(self, key: str, err: str) -> None:
        self.con.execute('UPDATE ops SET state=?, error=?, updated=? WHERE key=?', ('uncertain', err, time.time(), key))
        self.con.commit()

    def confirm(self, key: str, receipt: dict) -> None:
        self.con.execute('UPDATE ops SET state=?, receipt=?, updated=? WHERE key=?', ('confirmed', json.dumps(receipt, sort_keys=True), time.time(), key))
        self.con.commit()

    def state(self, key: str) -> str | None:
        row = self.con.execute('SELECT state FROM ops WHERE key=?', (key,)).fetchone()
        return row[0] if row else None
