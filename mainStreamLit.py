import streamlit as st
from user import User
from miner import Blockchain
from transaction import Transaction
from utils import apply_zakat

if "accounts" not in st.session_state:
    st.session_state.accounts = {
        "Taqi": 200,
        "Dushman": 200,
        "Waleed": 200,
        "Zakat": 0
    }
    st.session_state.blockchain = Blockchain(roll_no="22F-0000")

st.title("Zakat Blockchain Simulation")

menu = st.sidebar.radio(
    "Navigation",
    ["Manage Accounts", "View Accounts", "Perform Transaction", "View Blockchain", "Validate Blockchain", "Tamper Blockchain"]
)

if menu == "Manage Accounts":
    st.subheader("Add a New Account")
    with st.form("add_account"):
        name = st.text_input("Account Name")
        roll_no = st.text_input("Roll No")
        balance = st.number_input("Initial Balance", min_value=0, step=1, value=200)
        submitted = st.form_submit_button("Add Account")
        if submitted:
            if name in st.session_state.accounts:
                st.warning("Account already exists.")
            else:
                user = User(name, roll_no, balance)
                st.session_state.accounts[user.name] = user.balance
                st.success(f"Account '{name}' added with balance {balance}")

elif menu == "View Accounts":
    st.subheader("Accounts and Balances")
    if st.session_state.accounts:
        st.table([{"Account": k, "Balance": v} for k, v in st.session_state.accounts.items()])
    else:
        st.info("No accounts available. Please add accounts first.")

elif menu == "Perform Transaction":
    st.subheader("Perform Transaction")
    if len(st.session_state.accounts) < 2:
        st.warning("Need at least two accounts to perform a transaction.")
    else:
        sender = st.selectbox("Sender", list(st.session_state.accounts.keys()))
        receiver = st.selectbox(
            "Receiver", [acc for acc in st.session_state.accounts.keys() if acc != sender]
        )
        amount = st.number_input("Amount", min_value=1, step=1)
        if st.button("Submit Transaction"):
            try:
                main_tx, zakat_tx = apply_zakat(sender, receiver, amount, st.session_state.accounts)
                st.session_state.blockchain.add_block(transactions=[main_tx, zakat_tx], roll_no=sender)
                st.success(f"Transaction successful: {main_tx.amount} to {receiver}, "
                           f"Zakat {zakat_tx.amount} to Zakat account.")
            except Exception as e:
                st.error(f"Transaction failed: {e}")

elif menu == "View Blockchain":
    st.subheader("Blockchain")
    if st.session_state.blockchain.chain:
        for idx, block in enumerate(st.session_state.blockchain.chain):
            with st.expander(f"Block {idx}"):
                st.write(f"Timestamp: {block.timestamp}")
                st.write(f"Roll No: {block.roll_no}")
                st.write(f"Prev Hash: {block.prev_hash}")
                st.write(f"Hash: {block.hash}")
                st.write("Transactions:")
                for tx in block.transactions:
                    prefix = "[ZAKAT]" if tx.tx_type == "zakat" else "[MAIN]"
                    st.write(f"{prefix} {tx.sender} sent {tx.amount} to {tx.receiver}")
    else:
        st.info("Blockchain is empty. Perform a transaction to add blocks.")

elif menu == "Validate Blockchain":
    st.subheader("Blockchain Validation")
    is_valid, errors = st.session_state.blockchain.is_valid()
    if is_valid:
        st.success("Blockchain is valid")
    else:
        st.error("Blockchain is INVALID")
        for error in errors:
            st.error(f"Error: {error}")

elif menu == "Tamper Blockchain":
    st.subheader("Tamper Blockchain")
    if len(st.session_state.blockchain.chain) <= 1:
        st.warning("Blockchain has only genesis block. Add transactions before tampering.")
    else:
        block_index = st.number_input("Block index to tamper (1 or higher)", min_value=1, max_value=len(st.session_state.blockchain.chain)-1, step=1)
        field = st.selectbox("Field to tamper", ["transactions", "roll_no", "timestamp"])
        if field == "transactions":
            sender = st.text_input("New transaction sender")
            receiver = st.text_input("New transaction receiver")
            amount = st.number_input("New transaction amount", min_value=0.0, step=0.01)
            tx_type = st.selectbox("Transaction type", ["main", "zakat"])
            value = [Transaction(sender, receiver, amount, tx_type)]
        elif field == "roll_no":
            value = st.text_input("New roll number")
        else:  # timestamp
            value = st.number_input("New timestamp (Unix epoch)", value=float(st.session_state.blockchain.chain[block_index].timestamp))
        
        if st.button("Tamper Block"):
            if st.session_state.blockchain.tamper_block(block_index, field, value):
                st.success(f"Block {block_index} tampered successfully.")
            else:
                st.error("Tampering failed: Invalid block index or field.")