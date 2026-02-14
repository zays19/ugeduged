from rich import print
from datetime import datetime
import getpass

def show_header(total_accounts, workers, mode):

    now = datetime.now().strftime("%H:%M:%S")
    user = getpass.getuser()

    print("[#00875f]────────────────────────────────────────────────────────[/#00875f]")
    print(f"[#00d787]USER     :[/#00d787] {user}")
    print(f"[#00d787]ACCOUNTS :[/#00d787] {total_accounts}")
    print(f"[#00d787]WORKERS  :[/#00d787] {workers}")
    print(f"[#00d787]MODE     :[/#00d787] {mode}")
    print(f"[#00d787]START    :[/#00d787] {now}")
    print("[#00875f]────────────────────────────────────────────────────────[/#00875f]\n")
