from load_django import *
from parser_app.models import Smartphone

from concurrent.futures import ThreadPoolExecutor

from rich.table import Table
from rich.console import Console


def print_from_db() -> None:

    def read_task():

        # print data from db
        for i in Smartphone.objects.all():
            table = Table(title="Smartphone Info")

            table.add_column("Field", style="cyan", no_wrap=True)
            table.add_column("Value", style="magenta")

            table.add_row("Name", i.name)
            table.add_row("Price", str(i.price))
            table.add_row("Discounted Price", str(i.discounted_price))
            table.add_row("Reviews", str(i.reviews))
            table.add_row("Images", str(i.image_paths))
            table.add_row("Product Code", str(i.product_code))
            table.add_row("Characteristics", str(i.characteristics))
            table.add_row("Color", str(i.color))
            table.add_row("Internal Memory", str(i.internal_memory))
            table.add_row("Screen Diagonal", str(i.screen_diagonal))
            table.add_row("Display Resolution", str(i.display_resolution))
            table.add_row("Manufacturer", str(i.manufacturer))
            table.add_row("Series", str(i.series))

            Console().print(table)

    with ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(read_task)
        future.result()
