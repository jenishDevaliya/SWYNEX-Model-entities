import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from inventory.models import InventoryRecord


class Command(BaseCommand):
    help = "Import the supplied synthetic practice-data.csv records."

    def add_arguments(self, parser):
        parser.add_argument("--file", default="data/original/practice-data.csv")
        parser.add_argument("--clear", action="store_true")

    def handle(self, *args, **options):
        path = Path(options["file"])
        if not path.exists():
            raise CommandError(f"Input file not found: {path}")

        if options["clear"]:
            InventoryRecord.objects.all().delete()

        created = 0
        with path.open(newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source)
            required = {"sku", "name", "quantity", "warehouse", "role"}
            if set(reader.fieldnames or []) != required:
                raise CommandError("CSV headers do not match the five required fields.")

            for row in reader:
                try:
                    record = InventoryRecord(
                        sku=row["sku"],
                        name=row["name"],
                        quantity=int(row["quantity"]),
                        warehouse=row["warehouse"],
                        role=row["role"],
                    )
                    record.full_clean()
                    record.save()
                    created += 1
                except (ValueError, TypeError) as exc:
                    raise CommandError(f"Invalid row {reader.line_num}: {exc}") from exc

        self.stdout.write(self.style.SUCCESS(f"Imported {created} records."))
