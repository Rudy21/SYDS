# 6. Perform staging and validation
Run `python generate_data.py`, then `python practical_06/stage_validate.py`. It loads raw records into `staging_orders`, checks IDs, dates, positive quantities/prices and amount arithmetic, then writes accepted records to `valid_orders` and failures with reasons to `rejected_orders`.
