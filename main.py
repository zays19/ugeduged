import threading
import time
from rich.console import Console

from core.banner import show_banner
from core.monitor import build_table
from worker_unhedged import run_worker, BET_CONFIG
from unhedged_engine import UnhedgedEngine

console = Console()

# =========================
# LOAD ACCOUNTS
# =========================
with open("accounts.txt", "r", encoding="utf-8") as f:
    accounts = [x.strip() for x in f if x.strip()]

accounts_data = []
threads = []

# =========================
# LOGIN & GET BALANCE
# =========================
for i, acc in enumerate(accounts):
    name, api = acc.split("|")

    try:
        bot = UnhedgedEngine(api)
        bot.check_login()
        bal = bot.get_balance()
    except:
        bal = 0.0

    accounts_data.append({
        "name": name,
        "start_balance": float(bal),
        "balance": float(bal),
        "status": "IDLE"
    })


# =========================
# SHOW BANNER + TABLE
# =========================
show_banner()
table = build_table(accounts_data)
console.print(table)


# =========================
# ACCOUNT SELECTION
# =========================
print("\n========== ACCOUNT SELECTION ==========")
print("1 | 1-3 | 1,3,5 | all")

choice = input("Select account : ").strip().lower()

selected_indexes = []

if choice == "all":
    selected_indexes = list(range(len(accounts)))

elif "-" in choice:
    start, end = choice.split("-")
    start = int(start)
    end = int(end)
    selected_indexes = [i-1 for i in range(start, end+1)]

elif "," in choice:
    parts = choice.split(",")
    selected_indexes = [int(x)-1 for x in parts]

else:
    selected_indexes = [int(choice)-1]


# =========================
# AUTO BET INPUT
# =========================
print("\n========== AUTO BET SETUP ==========\n")

market_id = input("Market ID : ").strip()
side = input("Yes / No : ").strip().lower()
amount = float(input("Nominal bet (CC): ").strip())
loop = int(input("Jumlah bet (loop): ").strip())


# =========================
# START WORKERS
# =========================
print("\nStarting workers...\n")

for idx in selected_indexes:

    t = threading.Thread(
        target=run_worker,
        args=(accounts[idx], idx+1, accounts_data[idx]),
        daemon=True
    )
    t.start()
    threads.append(t)

# kasih waktu worker ready
time.sleep(2)

BET_CONFIG["market_id"] = market_id
BET_CONFIG["side"] = side
BET_CONFIG["amount"] = amount
BET_CONFIG["loops"] = loop
BET_CONFIG["run"] = True


# =========================
# WAIT ALL WORKERS FINISH
# =========================
for t in threads:
    t.join()


# =========================
# RESULT SUMMARY
# =========================
print("\n========== BET RESULT ==========\n")

total_spent = 0
total_bets = 0

for acc in accounts_data:

    start = acc.get("start_balance", 0)
    end = acc.get("balance", 0)

    spent = start - end
    bets = int(round(spent / amount)) if amount > 0 else 0

    total_spent += spent
    total_bets += bets

    print(
        f"{acc['name']:10} : "
        f"{start:.2f} → {end:.2f} = {bets} bet "
        f"(-{spent:.2f} CC)"
    )

print(f"\nTOTAL SPENT : {total_spent:.2f} CC")
print(f"TOTAL BETS  : {total_bets} bets\n")
