from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

from inventory.models import InventoryRecord


class InventoryRecordTests(TestCase):
    def test_valid_record_is_saved(self):
        record = InventoryRecord.objects.create(
            sku="SKU-TEST", name="Synthetic Item", quantity=4,
            warehouse="WH-TEST", role="requester",
        )
        self.assertEqual(record.quantity, 4)

    def test_repeated_sku_is_allowed(self):
        InventoryRecord.objects.create(
            sku="SKU-001", name="Sample A", quantity=2,
            warehouse="WH-A", role="owner",
        )
        InventoryRecord.objects.create(
            sku="SKU-001", name="Sample B", quantity=3,
            warehouse="WH-B", role="agent",
        )
        self.assertEqual(InventoryRecord.objects.filter(sku="SKU-001").count(), 2)

    def test_negative_quantity_is_rejected_by_database(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                InventoryRecord.objects.create(
                    sku="SKU-NEG", name="Invalid Item", quantity=-1,
                    warehouse="WH-A", role="owner",
                )

    def test_invalid_role_is_rejected_by_model_validation(self):
        record = InventoryRecord(
            sku="SKU-ROLE", name="Invalid Role", quantity=1,
            warehouse="WH-A", role="superuser",
        )
        with self.assertRaises(ValidationError):
            record.full_clean()
