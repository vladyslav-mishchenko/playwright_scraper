from load_django import *
from parser_app.models import Smartphone

from concurrent.futures import ThreadPoolExecutor


def save_to_db(data: dict[str, str | None]) -> None:

    def db_task():
        smartphone, created = Smartphone.objects.get_or_create(
            name=data["name"],
            price=data["price"],
            discounted_price=data["discounted_price"],
            reviews=data["reviews"],
            image_paths=data["image_paths"],
            product_code=data["product_code"],
            characteristics=data["characteristics"],
            color=data["color"],
            internal_memory=data["internal_memory"],
            screen_diagonal=data["screen_diagonal"],
            display_resolution=data["display_resolution"],
            manufacturer=data["manufacturer"],
            series=data["series"],
        )
        return smartphone, created

    # Run the DB task in a separate thread
    with ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(db_task)
        smartphone, created = future.result()

    if created:
        print(f"Created: {smartphone}")
    else:
        print(f"Exists: {smartphone}")
