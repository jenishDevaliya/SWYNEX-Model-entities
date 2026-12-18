from django.db import migrations, models
from django.db.models import Q


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="InventoryRecord",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("sku", models.CharField(db_index=True, max_length=50)),
                ("name", models.CharField(max_length=120)),
                ("quantity", models.IntegerField()),
                ("warehouse", models.CharField(max_length=50)),
                ("role", models.CharField(choices=[("owner", "Owner"), ("agent", "Agent"), ("requester", "Requester")], max_length=20)),
            ],
            options={"ordering": ["sku", "warehouse", "id"]},
        ),
        migrations.AddConstraint(
            model_name="inventoryrecord",
            constraint=models.CheckConstraint(
                condition=Q(quantity__gte=0),
                name="inventory_quantity_non_negative",
            ),
        ),
    ]
