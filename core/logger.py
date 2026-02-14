from datetime import datetime

LOG_LINES = []

def _time():
    return datetime.now().strftime("%H:%M:%S")

def info(msg):
    LOG_LINES.append(f"[cyan][{_time()}] INFO    {msg}[/cyan]")

def success(msg):
    LOG_LINES.append(f"[green][{_time()}] SUCCESS {msg}[/green]")

def error(msg):
    LOG_LINES.append(f"[red][{_time()}] ERROR   {msg}[/red]")
