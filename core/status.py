from rich.table import Table
from rich.console import Console

console = Console()

def show_status(accounts, workers, mode):

    table = Table(title="[bold magenta]BOT STATUS[/bold magenta]")

    table.add_column("Parameter", style="yellow")
    table.add_column("Value", style="cyan")

    table.add_row("Accounts", str(accounts))
    table.add_row("Workers", str(workers))
    table.add_row("Mode", mode)

    console.print(table)
