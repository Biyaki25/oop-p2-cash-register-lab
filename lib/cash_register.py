#!/usr/bin/env python3


class CashRegister:
  """A simple cash register that tracks items, a running total,
  an optional percentage discount, and a history of transactions."""

  def __init__(self, discount=0):
    self.discount = discount  # validated by the property setter below
    self.total = 0
    self.items = []
    self.previous_transactions = []

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    # Discount is a whole-number percentage between 0 and 100 inclusive.
    if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")
      # Keep a usable value if the register is being created with bad input.
      if not hasattr(self, "_discount"):
        self._discount = 0

  def add_item(self, item, price, quantity=1):
    """Add `quantity` of `item` at `price` each, and record the transaction."""
    self.total = round(self.total + price * quantity, 2)
    self.items.extend([item] * quantity)
    self.previous_transactions.append(
      {"item": item, "price": price, "quantity": quantity}
    )

  def apply_discount(self):
    """Take the discount percentage off the current total."""
    if not self.discount:
      print("There is no discount to apply.")
      return
    self.total = round(self.total * (100 - self.discount) / 100, 2)
    # Show whole-dollar totals without a trailing ".0" (e.g. $800, not $800.0).
    display = int(self.total) if self.total == int(self.total) else self.total
    print(f"After the discount, the total comes to ${display}.")

  def void_last_transaction(self):
    """Undo the most recent add_item call: fix the total and the items list."""
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return
    last = self.previous_transactions.pop()
    self.total = round(self.total - last["price"] * last["quantity"], 2)
    # Remove that transaction's items from the end of the list.
    for _ in range(last["quantity"]):
      if self.items:
        self.items.pop()
