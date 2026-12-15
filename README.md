# Cash Register

A Python class that simulates the cash register of an e-commerce site. It
keeps a running total, lists the items added, applies a percentage discount,
and can void the most recent transaction.

## Installation

You need Python 3 and [pipenv](https://pipenv.pypa.io/).

```bash
git clone https://github.com/Biyaki25/oop-p2-cash-register-lab.git
cd oop-p2-cash-register-lab
pipenv install
pipenv shell
```

## Usage

```python
from lib.cash_register import CashRegister

register = CashRegister(20)            # 20% discount; omit for no discount

register.add_item("eggs", 1.99, 2)     # item, price, quantity (default 1)
register.add_item("macbook air", 1000)
register.total                         # 1003.98
register.items                         # ['eggs', 'eggs', 'macbook air']

register.void_last_transaction()       # removes the macbook air
register.total                         # 3.98

register.apply_discount()
# After the discount, the total comes to $3.18.
```

### Attributes

| Attribute | Starts as | Description |
| --- | --- | --- |
| `discount` | `0` or the value passed in | Percentage off the total. Must be an integer from 0 to 100; anything else prints `Not valid discount` and is ignored. |
| `total` | `0` | Running total, rounded to cents. |
| `items` | `[]` | Every item added, repeated once per unit of quantity. |
| `previous_transactions` | `[]` | One `{"item", "price", "quantity"}` record per `add_item` call. |

### Methods

| Method | What it does |
| --- | --- |
| `add_item(item, price, quantity=1)` | Adds `price × quantity` to the total, adds the item to `items`, and records the transaction. |
| `apply_discount()` | Takes the discount off the total and prints the new total. Prints `There is no discount to apply.` when the discount is 0. |
| `void_last_transaction()` | Undoes the last `add_item` call, fixing both the total and `items`. Prints `There is no transaction to void.` when there is nothing to undo. |

## Running the tests

```bash
pytest
```

All 14 tests in `lib/testing/cash_register_test.py` should pass.

## License

See [LICENSE.md](LICENSE.md).
