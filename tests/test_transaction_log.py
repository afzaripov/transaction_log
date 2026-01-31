import pytest
from transaction_log import TransactionLog

class TestTransactionLog:

    def test_initial_balance_without_initial_amount(self):
        transaction_log = TransactionLog(0)
        assert transaction_log.get_balance() == 0

    def test_initial_balance_with_initial_amount(self):
        initial_balance = 100
        transaction_log = TransactionLog(initial_balance)
        assert transaction_log.get_balance() == initial_balance

    def test_add_valid_transaction(self):
        initial_balance = 100
        transaction_log = TransactionLog(initial_balance)
        transaction_log.add_transaction(10000, "The first transaction")
        assert len(transaction_log.transactions) == 1

    def test_add_invalid_transaction_with_negative_balance(self):
        initial_balance = 100
        transaction_log = TransactionLog(initial_balance)

        with pytest.raises(ValueError, match = "Balance cannot be negative"):
            transaction_log.add_transaction(-5000, "The first transaction")

    def test_get_balance(self):
        transaction_log = TransactionLog(1000)
        transaction_log.add_transaction(500, "The first transaction")
        transaction_log.add_transaction(-500, "The second transaction")    
        transaction_log.add_transaction(500, "The third transaction")    
        assert transaction_log.get_balance() == 1500

    def test_undo_transaction(self):
        transaction_log = TransactionLog(1000)
        transaction_log.add_transaction(500, "The first transaction")
        transaction_log.add_transaction(-500, "The second transaction")    
        transaction_log.undo_last()
        assert len(transaction_log.transactions) == 1

    def test_undo_transaction_with_no_transactions(self):
        transaction_log = TransactionLog(1000)
        with pytest.raises(ValueError, match="No transactions to undo"):
            transaction_log.undo_last()

    def test_get_history_without_limit(self):
        transaction_log = TransactionLog(1000)
        transaction_log.add_transaction(500, "The first transaction")
        transaction_log.add_transaction(-500, "The second transaction")    
        transaction_log.add_transaction(500, "The third transaction")
        transaction_log.add_transaction(1500, "The fourth transaction") 
        assert len(transaction_log.get_history()) == 4
    
    def test_get_history_with_limit(self):
        transaction_log = TransactionLog(1000)
        transaction_log.add_transaction(500, "The first transaction")
        transaction_log.add_transaction(-500, "The second transaction")    
        transaction_log.add_transaction(500, "The third transaction") 
        assert len(transaction_log.get_history(2)) == 2
    
    def test_iterator(self):
        transaction_log = TransactionLog(1000)
        transaction_log.add_transaction(500, "The first transaction")
        transaction_log.add_transaction(-500, "The second transaction")    
        transaction_log.add_transaction(500, "The third transaction") 

        transactions_list = list(transaction_log)
        
        assert len(transactions_list) == 3
        assert transactions_list[0]['amount'] == 500
        assert transactions_list[1]['amount'] == -500
        assert transactions_list[2]['amount'] == 500