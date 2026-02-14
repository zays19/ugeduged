from unhedged_engine import UnhedgedEngine
import time

BET_CONFIG = {
    "market_id": None,
    "side": None,
    "amount": 0,
    "loops": 0,
    "run": False
}

def run_worker(account_line, worker_id, acc_data):

    try:
        name, api_key = account_line.strip().split("|")

        bot = UnhedgedEngine(api_key)

        # login
        bot.check_login()

        start_balance = bot.get_balance()

        acc_data["name"] = name
        acc_data["start_balance"] = float(start_balance)
        acc_data["balance"] = float(start_balance)
        acc_data["status"] = "READY"

        # tunggu start dari main
        while not BET_CONFIG["run"]:
            time.sleep(0.3)

        market_id = BET_CONFIG["market_id"]
        side = BET_CONFIG["side"]
        amount = BET_CONFIG["amount"]
        loops = BET_CONFIG["loops"]

        acc_data["status"] = "BETTING"

        # loop per akun
        for i in range(loops):

            try:
                if side.lower() == "yes":
                    outcome = 0
                else:
                    outcome = 1

                bot.place_bet(
                    market_id=market_id,
                    outcome_index=outcome,
                    amount=amount
                )

                acc_data["status"] = f"BET {i+1}/{loops}"

                time.sleep(2.2)

            except Exception as e:
                print(f"[{name}] Bet gagal: {e}")
                time.sleep(3)

        # selesai
        new_balance = bot.get_balance()
        acc_data["balance"] = float(new_balance)
        acc_data["status"] = "DONE"

    except Exception as e:
        acc_data["status"] = "FAILED"
        print(f"[Worker {worker_id}] {e}")
