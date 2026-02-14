from rich.table import Table
from rich import box

def build_table(accounts):

    table = Table(
        title="[bold magenta]UNHEDGED BOT[/bold magenta]",
        box=box.ROUNDED,
        border_style="bright_cyan",
        header_style="bold white"
    )

    # columns
    table.add_column("No", justify="center", style="bold yellow")
    table.add_column("Account", justify="left", style="bold bright_white")
    table.add_column("Balance", justify="right", style="bold green")
    table.add_column("Status", justify="center", style="bold cyan")

    # rows
    for i, acc in enumerate(accounts, start=1):

        balance = f"{acc.get('balance',0):.2f} CC"
        status = acc.get("status","IDLE")

        # warna status
        if status == "BETTING":
            status = "[yellow]BETTING[/yellow]"
        elif status == "DONE":
            status = "[green]DONE[/green]"
        elif status == "FAILED":
            status = "[red]FAILED[/red]"
        else:
            status = "[cyan]IDLE[/cyan]"

        table.add_row(
            f"[bold yellow]{i}[/bold yellow]",
            f"[bold bright_white]{acc['name']}[/bold bright_white]",
            f"[bold green]{balance}[/bold green]",
            status
        )

    return table
