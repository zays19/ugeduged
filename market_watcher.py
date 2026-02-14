from core.logger import info

CRYPTO_KEYWORDS = [
    "bitcoin", "btc",
    "ethereum", "eth",
    "solana", "sol",
    "canton", "cc"
]

class MarketWatcher:

    def __init__(self, engine):
        self.engine = engine
        self.cache = {}
        self.crypto_markets = []

    def is_crypto_market(self, title: str):
        title = title.lower()
        return any(k in title for k in CRYPTO_KEYWORDS)

    # ambil hanya market crypto sekali saja
    def discover_crypto_markets(self):

        markets = self.engine.get_markets()

        if isinstance(markets, dict):
            markets = markets.get("data", [])

        for m in markets:
            title = m.get("title", "")
            if self.is_crypto_market(title):
                self.crypto_markets.append(m["id"])
                info(f"[DISCOVERED] {title}")

    def scan(self):

        # pertama kali → cari market crypto
        if not self.crypto_markets:
            self.discover_crypto_markets()
            return

        # cek tiap market crypto
        for market_id in self.crypto_markets:

            try:
                detail = self.engine.get_market_detail(market_id)

                title = detail.get("title", "Unknown")
                outcomes = detail.get("outcomes", [])

                for i, outcome in enumerate(outcomes):

                    price = outcome.get("price")
                    if price is None:
                        continue

                    prob = round(price * 100, 2)

                    key = f"{market_id}_{i}"

                    if key not in self.cache:
                        self.cache[key] = prob
                        continue

                    old = self.cache[key]

                    # kalau odds bergerak ≥ 1%
                    if abs(old - prob) >= 1:
                        info(f"[CRYPTO MOVE] {title} → {old}% → {prob}%")
                        self.cache[key] = prob

            except Exception:
                continue
