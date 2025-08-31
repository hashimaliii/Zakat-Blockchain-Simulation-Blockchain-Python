class User:
    def __init__(self, name, roll_no, balance=200):
        """
        Initialize a user with name, roll number, and balance.
        Args:
            name (str): User's name.
            roll_no (str): User's roll number (e.g., 22F-xxxx).
            balance (float): Initial balance, default 200 coins.
        """
        self.name = name
        self.roll_no = roll_no
        self.balance = balance