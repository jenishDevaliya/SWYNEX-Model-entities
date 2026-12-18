# SWYNEX Django Internship — Task 1: Model Entities

## Project context
This is a simulated Inventory Portal exercise for the SWYNEX Django Development Internship. The supplied records are fictional practice data, not real client data.

## Deliverable
A Django `InventoryRecord` model and initial migration, with a database check constraint that prevents negative stock quantities.

## Input files
The original supplied files are preserved under `data/original/`. A separate working copy is saved at `data/processed/inventory-records.csv`; the five columns and all 24 rows are preserved without silent data edits:
- `practice-data.csv` — 24 records and five fields.
- `data-dictionary.csv` — definitions and examples for those fields.
- `mock-input.json` — JSON representation of the sample records.
- `validation-template.csv` — the three requested validation case headings.

The five field names are preserved: `sku`, `name`, `quantity`, `warehouse`, `role`. SKU is stored as text.

## Model and decisions
`InventoryRecord` stores one supplied row per record.

| Field | Django type | Decision |
|---|---|---|
| sku | CharField(50), indexed | Text identifier; not unique because the supplied data repeats SKU values. |
| name | CharField(120) | Fictional item name. |
| quantity | IntegerField | Stock count; database constraint requires quantity >= 0. |
| warehouse | CharField(50) | Warehouse identifier; kept as text to avoid restricting future supplied values. |
| role | CharField(20), choices | Allowed values observed in the supplied dataset: owner, agent, requester. |

### Assumptions
1. Each CSV row is an inventory record; no aggregation or deduplication is performed.
2. `sku` is not globally unique. The sample contains repeated SKUs, including repeated SKU/warehouse combinations, so no uniqueness constraint is added.
3. Quantity is measured in whole units because the input values are integers. Zero is allowed; negative stock is rejected.
4. Role choices are based on the three values present in the supplied sample. This task models the field only; it does not implement permissions.
5. No separate Product, Warehouse, or User tables are introduced because the supplied brief asks to model the five supplied fields and does not define additional relationships.

## Original-to-output workflow
1. Preserve the source files in `data/original/`.
2. Inspect the data dictionary and sample records.
3. Define the Django model and stock constraint in `inventory/models.py`.
4. Define the initial schema migration in `inventory/migrations/0001_initial.py`.
5. Validate a normal dataset, missing input, and negative quantity.
6. Keep validation results in `evidence/validation-results.csv`.

## Setup
Python 3.10+ recommended.

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py test tests
python manage.py import_practice_data
```

To re-import from a clean table:
```bash
python manage.py import_practice_data --clear
```

## Validation
See `evidence/validation-results.csv` and `evidence/validation-run.txt`.

The local authoring environment used to prepare this package did not have Django installed. Therefore the supplied Python validation harness was executed against the documented input rules, but Django's own `manage.py check`, migration execution, and Django TestCase suite still need to be run after installing the requirements. Do not represent those Django runtime checks as already passed.

## Limitations
- This is a model-only task; no UI, API, authentication, or role-based authorization is implemented.
- The role field uses choices but does not grant permissions.
- No stock movement/history model is included because the brief does not request one.
- SQLite is configured for reproducible local practice; no production deployment is included.
- The synthetic dataset is small and does not establish real business rules beyond the documented assumptions.
