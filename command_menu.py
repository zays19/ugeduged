import threading
from core.logger import info

# global config bet
BET_CONFIG = {
    "accounts": [],
    "market_id": None,
    "outcome": 0,
    "amount": 0,
    "count": 0,
    "ready": False
}

def parse_account_selection(text, total):
    text = text.strip().lower()

    if text == "all":
        return list(range(total))

    if "-" in text:
        a, b = text.split("-")
        return list(range(int(a)-1, int(b)))

    return [int(text)-1]


def menu_loop(accounts):

    print("\n======= COMMAND MENU =======")

    # pilih akun
    sel = input("Pilih akun (1 / 1-3 / all): ")
    BET_CONFIG["accounts"] = parse_account_selection(sel, len(accounts))

    # market
    BET_CONFIG["market_id"] = input("Market ID: ").strip()

    # outcome
    out = input("Yes / No ? : ").strip().lower()
    BET_CONFIG["outcome"] = 0 if out.startswith("y") else 1

    # nominal
    BET_CONFIG["amount"] = float(input("Nominal bet: "))

    # jumlah bet
    BET_CONFIG["count"] = int(input("Jumlah bet: "))

    BET_CONFIG["ready"] = True

    info("Command diterima — bot mulai bekerja")
