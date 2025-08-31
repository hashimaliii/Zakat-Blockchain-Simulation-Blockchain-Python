from transaction import Transaction

def apply_zakat(sender, receiver, amount, accounts):
    """
    Apply a transaction with 2.5% Zakat deduction.
    Args:
        sender (str): Sender's name.
        receiver (str): Receiver's name.
        amount (float): Transaction amount.
        accounts (dict): Dictionary of account balances.
    Returns:
        tuple: (Main transaction, Zakat transaction).
    Raises:
        Exception: If amount too small or accounts invalid.
    """
    zakat = round(amount * 0.025, 2)
    net_amount = amount - zakat
    if net_amount <= 0:
        raise Exception("Amount too small after Zakat deduction.")
    
    # Apply main transaction
    main_tx = Transaction(sender, receiver, net_amount)
    main_tx.apply(accounts)
    
    # Apply Zakat transaction
    zakat_account = "Zakat"
    if zakat_account not in accounts:
        accounts[zakat_account] = 0
    zakat_tx = Transaction(sender, zakat_account, zakat)
    zakat_tx.apply(accounts)
    
    return main_tx, zakat_tx