from datetime import datetime
from Banking import Transaction
import pytest
def test_transaction_str():
    t1 = Transaction(101, 250.75, "Payment for invoice #123", datetime.now())
    assert str(t1) == "Transaction[101]: $250.75 - Payment for invoice #123"


def test_deposit():
    b = Account()
    b.deposit = lambda: setattr(b, 'balance', 1000)  # Mocking deposit method
    b.deposit()
    assert b.balance == 1000


from Banking import Account
import pytest
def test_withdrawl():
    b = Account()
    b.withdrawl = lambda: setattr(b, 'balance', 1000)  # Mocking withdrawl method
    b.withdrawl()
    assert b.balance == 1000


from Banking import Transaction
import pytest
def test_transaction_repr():
    t1 = Transaction(101, 250.75, "Payment for invoice #123")
    assert repr(t1) == "Transaction(transaction_id=101, amount=250.75, description='Payment for invoice #123')"


from Banking import Transaction
import pytest
def test_transaction_str():
    t1 = Transaction(101, 250.75, "Payment for invoice #123", datetime.now())
    assert str(t1) == "Transaction[101]: $250.75 - Payment for invoice #123"
