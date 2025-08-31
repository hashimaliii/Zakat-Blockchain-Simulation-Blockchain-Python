from block import Block

class Blockchain:
    """
    A blockchain to store transactions with Zakat deductions, ensuring immutability and traceability.
    Each transaction deducts 2.5% Zakat, recorded as a separate transaction.
    """
    def __init__(self, roll_no="0000"):
        """
        Initialize blockchain with a genesis block.
        Args:
            roll_no (str): Roll number for the genesis block.
        """
        self.chain = []
        self.create_genesis_block(roll_no)

    def create_genesis_block(self, roll_no):
        """
        Create the first block (genesis block) with no transactions.
        """
        genesis_block = Block(transactions=[], prev_hash="0", roll_no=roll_no)
        self.chain.append(genesis_block)

    def add_block(self, transactions, roll_no):
        """
        Add a block to the chain after verifying previous hash.
        Args:
            transactions (list): List of Transaction objects (main and zakat).
            roll_no (str): Student roll number for the block.
        Returns:
            bool: True if block added successfully, False otherwise.
        """
        prev_block = self.chain[-1]
        new_block = Block(transactions=transactions, prev_hash=prev_block.hash, roll_no=roll_no)
        if new_block.prev_hash == prev_block.hash:
            self.chain.append(new_block)
            return True
        return False

    def is_valid(self):
        """
        Validate the blockchain by checking hashes and timestamp order.
        Returns:
            tuple: (bool, list) - True if valid, False if invalid, and list of error messages.
        """
        errors = []
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            prev = self.chain[i - 1]
            # Check previous hash integrity
            if current.prev_hash != prev.hash:
                errors.append(f"Block {i}: Previous hash mismatch. Expected {prev.hash}, found {current.prev_hash}")
            # Verify current block's hash
            if current.hash != current.compute_hash():
                errors.append(f"Block {i}: Hash invalid. Expected {current.compute_hash()}, found {current.hash}")
            # Ensure timestamps are in chronological order
            if current.timestamp < prev.timestamp:
                errors.append(f"Block {i}: Timestamp {current.timestamp} is earlier than previous block's {prev.timestamp}")
        return (len(errors) == 0, errors)

    def tamper_block(self, block_index, field, value):
        """
        Simulate tampering by modifying a block's field.
        Args:
            block_index (int): Index of the block to tamper.
            field (str): Field to modify ('transactions', 'roll_no', or 'timestamp').
            value: New value for the field.
        Returns:
            bool: True if tampering successful, False if invalid index or field.
        """
        if block_index < 0 or block_index >= len(self.chain):
            return False
        block = self.chain[block_index]
        if field == "transactions":
            block.transactions = value
        elif field == "roll_no":
            block.roll_no = value
        elif field == "timestamp":
            block.timestamp = value
        else:
            return False
        # Recompute hash after tampering
        block.hash = block.compute_hash()
        return True