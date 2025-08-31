import hashlib
import time

class Block:
    def __init__(self, transactions, prev_hash, roll_no):
        """
        Initialize a block with transactions, previous hash, and roll number.
        Args:
            transactions (list): List of Transaction objects (main or zakat).
            prev_hash (str): Hash of the previous block.
            roll_no (str): Student roll number as seed key.
        """
        self.transactions = transactions  # List of Transaction objects
        self.timestamp = time.time()
        self.roll_no = roll_no
        self.prev_hash = prev_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        """
        Compute SHA-256 hash of block contents using roll number as seed.
        Includes transaction type to ensure Zakat transactions are distinct.
        Uses '|' delimiter to prevent string concatenation ambiguity.
        Returns:
            str: Hexadecimal hash of block contents.
        """
        # Convert transactions to string representation, including tx_type
        tx_string = "".join(str(tx.__dict__) for tx in self.transactions)
        block_string = f"{tx_string}|{self.timestamp}|{self.roll_no}|{self.prev_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()