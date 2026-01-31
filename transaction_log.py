from datetime import datetime
import csv


class TransactionLog:
    def __init__(self, initial_balance=0):
        self.transactions = []
        self.initial_balance = initial_balance

    def add_transaction(self, amount: float, description: str) -> None:
        new_balance = self.get_balance() + amount
        if new_balance < 0:
            raise ValueError("Balance cannot be negative")

        self.transactions.append(
            {
                "timestamp": datetime.now(),
                "amount": amount,
                "description": description,
                "balance_after": new_balance,
            }
        )

    def get_balance(self) -> float:
        balance = self.initial_balance
        for transaction in self.transactions:
            balance += transaction["amount"]
        return balance

    def get_history(self, limit=None) -> list[dict]:
        transactions = (
            self.transactions if limit is None else self.transactions[-limit:]
        )
        return [transaction.copy() for transaction in transactions]

    def undo_last(self) -> None:
        if not self.transactions:
            raise ValueError("No transactions to undo")
        self.transactions.pop()

    def __iter__(self):
        for transaction in self.transactions:
            yield transaction

    def export_to_csv(self, filename):
        with open(filename, "w") as file:
            columns = ["timestamp", "amount", "description", "balance_after"]
            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()

            new_transactions = []

            for transaction in self.transactions:
                new_transaction = transaction.copy()
                new_transaction["timestamp"] = transaction["timestamp"].strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                new_transactions.append(new_transaction)

            writer.writerows(new_transactions)

    def filter_by_date(self, start_date: datetime, end_date: datetime):
        if start_date > end_date:
            start_date, end_date = end_date, start_date

        filtered_transactions = []
        for transaction in self.transactions:
            if start_date <= transaction["timestamp"] <= end_date:
                filtered_transactions.append(transaction.copy())

        return filtered_transactions
