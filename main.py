from user import User
from miner import Blockchain
from transaction import Transaction
from utils import apply_zakat

def print_accounts(accounts):
    """
    Print all accounts and their balances.
    """
    print("\nAccounts and Balances:")
    for name, balance in accounts.items():
        print(f"{name}: {balance}")

def print_blockchain(blockchain):
    """
    Print the blockchain with block details and transactions, highlighting Zakat transactions.
    """
    print("\nBlockchain:")
    for idx, block in enumerate(blockchain.chain):
        print(f"\nBlock {idx}:")
        print(f"  Timestamp: {block.timestamp}")
        print(f"  Roll No: {block.roll_no}")
        print(f"  Prev Hash: {block.prev_hash}")
        print(f"  Hash: {block.hash}")
        print("  Transactions:")
        for tx in block.transactions:
            prefix = "[ZAKAT]" if tx.tx_type == "zakat" else "[MAIN]"
            print(f"    {prefix} {tx.sender} sent {tx.amount} to {tx.receiver}")

def main():
    # Initialize users with default balance of 200
    users = [
        User("Taqi", "22F-3708"),
        User("Dushman", "22F-3675"),
        User("Waleed", "22F-3674")
    ]
    accounts = {user.name: user.balance for user in users}
    accounts["Zakat"] = 0  # Initialize Zakat account

    # Initialize blockchain
    blockchain = Blockchain(roll_no="22F-0000")

    while True:
        print("\n--- Zakat Blockchain Simulation ---")
        print("1. View Accounts")
        print("2. Perform Transaction")
        print("3. Apply Periodic Zakat")
        print("4. View Blockchain")
        print("5. Validate Blockchain")
        print("6. Tamper Blockchain")
        print("7. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            print_accounts(accounts)

        elif choice == "2":
            sender = input("Sender name: ")
            receiver = input("Receiver name: ")
            amount = int(input("Amount: "))

            try:
                # Apply transaction with 2.5% Zakat deduction
                main_tx, zakat_tx = apply_zakat(sender, receiver, amount, accounts)
                blockchain.add_block(transactions=[main_tx, zakat_tx], roll_no=sender)
                print(f"Transaction successful: {main_tx.amount} to {receiver}, "
                      f"Zakat {zakat_tx.amount} to Zakat account. Added to blockchain.")
            except Exception as e:
                print(f"Transaction failed: {e}")

        elif choice == "3":
            try:
                apply_periodic_zakat(accounts, blockchain)
                print("Periodic Zakat applied and added to blockchain.")
            except Exception as e:
                print(f"Periodic Zakat failed: {e}")

        elif choice == "4":
            print_blockchain(blockchain)

        elif choice == "5":
            is_valid, errors = blockchain.is_valid()
            if is_valid:
                print("Blockchain is valid.")
            else:
                print("Blockchain is INVALID!")
                for error in errors:
                    print(f"Error: {error}")

        elif choice == "6":
            if len(blockchain.chain) <= 1:
                print("Blockchain has only genesis block. Add transactions before tampering.")
            else:
                try:
                    block_index = int(input("Enter block index to tamper (1 or higher): "))
                    field = input("Enter field to tamper (transactions, roll_no, timestamp): ")
                    if field == "transactions":
                        sender = input("New transaction sender: ")
                        receiver = input("New transaction receiver: ")
                        amount = float(input("New transaction amount: "))
                        tx_type = input("Transaction type (main/zakat): ")
                        value = [Transaction(sender, receiver, amount, tx_type)]
                    elif field == "roll_no":
                        value = input("New roll number: ")
                    elif field == "timestamp":
                        value = float(input("New timestamp (Unix epoch): "))
                    else:
                        print("Invalid field.")
                        continue
                    if blockchain.tamper_block(block_index, field, value):
                        print(f"Block {block_index} tampered successfully.")
                    else:
                        print("Tampering failed: Invalid block index or field.")
                except ValueError:
                    print("Invalid input. Please enter valid values.")

        elif choice == "7":
            print("Exiting...")
            break

        else:
            print("Invalid option. Try again.")

def apply_periodic_zakat(accounts, blockchain):
    """
    Deduct 2.5% Zakat from all non-Zakat accounts and add to blockchain.
    """
    zakat_account = "Zakat"
    if zakat_account not in accounts:
        accounts[zakat_account] = 0
    
    for name in list(accounts.keys()):
        if name != zakat_account and accounts[name] > 0:
            zakat = round(accounts[name] * 0.025, 2)
            if zakat > 0:
                tx = Transaction(name, zakat_account, zakat, tx_type="zakat")
                tx.apply(accounts)
                blockchain.add_block(transactions=[tx], roll_no=name)

if __name__ == "__main__":
    main()