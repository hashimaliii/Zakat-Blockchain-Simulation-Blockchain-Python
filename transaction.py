class Transaction:
    def __init__(self, sender, receiver, amount, tx_type="main"):
        """
        Initialize a transaction.
        Args:
            sender (str): Name of the sender.
            receiver (str): Name of the receiver.
            amount (float): Amount to transfer.
            tx_type (str): Type of transaction ('main' or 'zakat'), default 'main'.
        """
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.tx_type = tx_type

    def apply(self, accounts):
        """
        Apply the transaction to the accounts dictionary.
        Args:
            accounts (dict): Dictionary of account names and balances.
        Raises:
            Exception: If sender/receiver doesn't exist or insufficient balance.
        Returns:
            dict: Updated accounts dictionary.
        """
        if self.sender not in accounts or self.receiver not in accounts:
            raise Exception("Sender or receiver does not exist.")
        if accounts[self.sender] < self.amount:
            raise Exception("Insufficient balance.")
        accounts[self.sender] -= self.amount
        accounts[self.receiver] += self.amount
        return accounts