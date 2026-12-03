
import pandas as pd
from pathlib import Path
from datetime import datetime
import uuid

DATA_DIR = Path("data")
CSV_FILE = DATA_DIR / "expenses.csv"

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment",
    "Health",
    "Bills",
    "Other"
]

PAYMENT_METHODS = [
    "Cash",
    "UPI",
    "Debit Card",
    "Credit Card",
    "Net Banking",
    "Other"
]

COLUMNS = [
    "Transaction_ID",
    "Date",
    "Amount",
    "Category",
    "Description",
    "Payment_Method"
]


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not CSV_FILE.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(
            CSV_FILE,
            index=False
        )


def get_expenses():
    initialize_storage()

    try:
        df = pd.read_csv(CSV_FILE)

        for column in COLUMNS:
            if column not in df.columns:
                df[column] = ""

        return df[COLUMNS]

    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=COLUMNS)


def validate_expense(date, amount, category, description, payment_method):
    try:
        parsed_date = pd.to_datetime(date, errors="raise")

        if pd.isna(parsed_date):
            raise ValueError("Please enter a valid date.")

        amount = float(amount)

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if not category or category not in CATEGORIES:
            raise ValueError("Please select a valid category.")

        if not description or not str(description).strip():
            raise ValueError("Description cannot be empty.")

        if not payment_method or payment_method not in PAYMENT_METHODS:
            raise ValueError("Please select a valid payment method.")

        return True

    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(str(error))


def add_expense(date, amount, category, description, payment_method):
    validate_expense(
        date, amount, category, description, payment_method
    )

    df = get_expenses()

    transaction_id = "TXN-" + uuid.uuid4().hex[:8].upper()

    new_expense = {
        "Transaction_ID": transaction_id,
        "Date": pd.to_datetime(date).strftime("%Y-%m-%d"),
        "Amount": float(amount),
        "Category": category,
        "Description": str(description).strip(),
        "Payment_Method": payment_method
    }

    updated_df = pd.concat(
        [df, pd.DataFrame([new_expense])],
        ignore_index=True
    )

    updated_df.to_csv(CSV_FILE, index=False)

    return transaction_id


def update_expense(
    transaction_id,
    date,
    amount,
    category,
    description,
    payment_method
):
    validate_expense(
        date, amount, category, description, payment_method
    )

    df = get_expenses()

    if transaction_id not in df["Transaction_ID"].values:
        raise ValueError("Transaction not found.")

    index = df.index[
        df["Transaction_ID"] == transaction_id
    ][0]

    df.loc[index, "Date"] = pd.to_datetime(date).strftime("%Y-%m-%d")
    df.loc[index, "Amount"] = float(amount)
    df.loc[index, "Category"] = category
    df.loc[index, "Description"] = str(description).strip()
    df.loc[index, "Payment_Method"] = payment_method

    df.to_csv(CSV_FILE, index=False)

    return True


def delete_expense(transaction_id):
    df = get_expenses()

    if transaction_id not in df["Transaction_ID"].values:
        raise ValueError("Transaction not found.")

    df = df[
        df["Transaction_ID"] != transaction_id
    ]

    df.to_csv(CSV_FILE, index=False)

    return True


def get_expense_by_id(transaction_id):
    df = get_expenses()

    result = df[
        df["Transaction_ID"] == transaction_id
    ]

    if result.empty:
        return None

    return result.iloc[0].to_dict()


def generate_sample_expenses():
    df = get_expenses()

    if len(df) >= 50:
        return 0

    import random
    from datetime import timedelta

    descriptions = {
        "Food": ["Lunch", "Dinner", "Groceries"],
        "Travel": ["Bus ticket", "Auto fare", "Fuel"],
        "Shopping": ["Clothes", "Accessories", "Household items"],
        "Education": ["Books", "Stationery", "Course materials"],
        "Entertainment": ["Movie", "Games", "Subscription"],
        "Health": ["Medicine", "Medical checkup"],
        "Bills": ["Electricity bill", "Mobile recharge"],
        "Other": ["Personal expense", "Miscellaneous"]
    }

    existing_ids = set(df["Transaction_ID"].astype(str))
    missing_count = 50 - len(df)
    new_records = []

    for _ in range(missing_count):
        category = random.choice(CATEGORIES)
        description = random.choice(descriptions[category])

        transaction_id = "TXN-" + uuid.uuid4().hex[:8].upper()

        while transaction_id in existing_ids:
            transaction_id = "TXN-" + uuid.uuid4().hex[:8].upper()

        existing_ids.add(transaction_id)

        sample_date = datetime.today() - timedelta(
            days=random.randint(0, 90)
        )

        new_records.append({
            "Transaction_ID": transaction_id,
            "Date": sample_date.strftime("%Y-%m-%d"),
            "Amount": round(random.uniform(50, 3000), 2),
            "Category": category,
            "Description": description,
            "Payment_Method": random.choice(PAYMENT_METHODS)
        })

    updated_df = pd.concat(
        [df, pd.DataFrame(new_records)],
        ignore_index=True
    )

    updated_df.to_csv(CSV_FILE, index=False)

    return len(new_records)


initialize_storage()
