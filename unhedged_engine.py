import requests
import uuid

BASE = "https://api.unhedged.gg"


class UnhedgedEngine:

    def __init__(self, session_token):

        self.session = requests.Session()

        self.session.headers.update({
            "Authorization": f"Bearer {session_token}",
            "Content-Type": "application/json",
            "Origin": "https://unhedged.gg",
            "Referer": "https://unhedged.gg/",
            "Accept": "*/*",
            "User-Agent": "Mozilla/5.0"
        })

    # =============================
    # CHECK LOGIN
    # =============================
    def check_login(self):

        r = self.session.get(f"{BASE}/api/v1/balance")

        if r.status_code != 200:
            raise Exception("Session expired / invalid API key")

        return True

    # =============================
    # GET BALANCE
    # =============================
    def get_balance(self):

        r = self.session.get(f"{BASE}/api/v1/balance")

        if r.status_code != 200:
            return 0

        data = r.json()

        # struktur response:
        # {"balance":{"available":"227.60"}}
        return float(data.get("balance", {}).get("available", 0))

    # =============================
    # PLACE BET
    # =============================
    def place_bet(self, market_id, outcome_index, amount):

        payload = {
            "marketId": market_id,
            "outcomeIndex": outcome_index,
            "amount": str(amount),
            "idempotencyKey": f"bet-{uuid.uuid4()}"
        }

        r = self.session.post(
            f"{BASE}/api/v1/bets",
            json=payload
        )

        if r.status_code not in (200, 201):
            raise Exception(r.text)

        return True

    # =============================
    # GET ACTIVE BETS (MATCH WEBSITE)
    # =============================
    def get_active_bets(self):
        """
        Menghitung jumlah bet yang masih aktif
        berdasarkan bet history (sama seperti tab ACTIVE di web)
        """

        try:
            r = self.session.get(
                f"{BASE}/api/v1/bets?limit=100&offset=0",
                headers={
                    "Cache-Control": "no-cache",
                    "Pragma": "no-cache"
                }
            )

            if r.status_code != 200:
                return 0

            data = r.json()
            active = 0

            for bet in data.get("bets", []):

                market = bet.get("market", {})

                # jika belum ada hasil (belum settle) → masih active
                if market.get("winningOutcome") is None:
                    active += 1

            return active

        except Exception:
            return 0
