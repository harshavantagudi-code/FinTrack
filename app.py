
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date
from pathlib import Path


from expense_manager import (
    initialize_storage,
    get_expenses,
    add_expense,
    update_expense,
    delete_expense,
    generate_sample_expenses,
    CATEGORIES,
    PAYMENT_METHODS
)


from data_structures import Stack, Queue
from algorithms import merge_sort, linear_search
from monthly_report import show_monthly_report
from expense_manager import generate_sample_expenses

from analytics import (
    prepare_data,
    get_total_expenses,
    get_average_daily_expense,
    get_daily_expenses,
    get_weekly_expenses,
    get_monthly_expenses,
    get_category_expenses,
    get_highest_expense,
    get_lowest_expense,
    get_budget_status,
    get_savings
)

from settings_manager import load_settings, save_settings
from report_generator import generate_csv_report, generate_pdf_report
from monthly_report import show_monthly_report


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="FinTrack | Expense Analytics",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_storage()


# ==================================================
# SESSION STATE INITIALIZATION
# ==================================================

if "undo_stack" not in st.session_state:
    st.session_state.undo_stack = Stack()

if "pending_queue" not in st.session_state:
    st.session_state.pending_queue = Queue()

# Load permanent financial settings
saved_settings = load_settings()

if "monthly_budget" not in st.session_state:
    st.session_state.monthly_budget = saved_settings["monthly_budget"]

if "monthly_income" not in st.session_state:
    st.session_state.monthly_income = saved_settings["monthly_income"]


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""

<style>
/* Main application */
.stApp {
    background-color: #0B1120;
    color: #E5E7EB;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111C32;
    border-right: 1px solid #263650;
}

/* Headings */
h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #17243B, #111C32);
    border: 1px solid #263650;
    padding: 20px;
    border-radius: 14px;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #38BDF8 !important;
    font-weight: 700;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

/* Button hover */
.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #1D4ED8;
    color: white;
    border: none;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #17243B;
    border-radius: 8px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #263650;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #263650;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def money(value):
    return f"₹{float(value):,.2f}"


def save_undo_snapshot():
    """Save the current CSV before modifying expenses."""

    if Path(CSV_FILE).exists():
        with open(CSV_FILE, "r", encoding="utf-8") as file:
            current_data = file.read()

        st.session_state.undo_stack.push(current_data)


def undo_last_action():
    """Restore the previous expense CSV."""

    if not st.session_state.undo_stack.is_empty():

        previous_data = st.session_state.undo_stack.pop()

        with open(CSV_FILE, "w", encoding="utf-8", newline="") as file:
            file.write(previous_data)

        st.success("Previous action restored successfully.")
        st.rerun()

    else:
        st.warning("No previous action available to undo.")


def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def save_financial_settings():
    """Save income and budget permanently."""

    save_settings({
        "monthly_budget": st.session_state.monthly_budget,
        "monthly_income": st.session_state.monthly_income
    })


def load_data():
    return get_expenses()


def find_transaction(transaction_id):
    """Find a transaction using linear search."""

    expenses = load_data()

    if expenses.empty:
        return None

    records = expenses.to_dict("records")

    return linear_search(records, str(transaction_id))


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 💰 FinTrack")
    st.caption("Personal Finance Dashboard")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Add Expense",
            "Manage Expenses",
            "Pending Expenses",
            "Financial Analytics",
            "Monthly Report"
        ]
    )

    st.divider()

    st.markdown("### ⚙️ Financial Settings")

    st.number_input(
        "Monthly Budget (₹)",
        min_value=0.0,
        step=500.0,
        key="monthly_budget",
        on_change=save_financial_settings
    )

    st.number_input(
        "Monthly Income (₹)",
        min_value=0.0,
        step=500.0,
        key="monthly_income",
        on_change=save_financial_settings
    )

    st.caption("Settings are saved automatically.")

    st.divider()

    if st.button("↩️ Undo Last Action", use_container_width=True):
        undo_last_action()

    st.caption("FinTrack | Expense Management")


st.sidebar.divider()
st.sidebar.markdown("### 🧪 Demo Data")

if st.sidebar.button(
    "Generate 50 Demo Transactions",
    use_container_width=True
):
    try:
        generate_sample_expenses()
        st.sidebar.success("Demo data generated successfully!")
        st.rerun()

    except Exception as error:
        st.sidebar.error(f"Unable to generate demo data: {error}")


# ==================================================
# HEADER
# ==================================================

st.markdown(
    '<div class="main-title">FinTrack Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Track expenses, analyze spending, and manage your finances.</div>',
    unsafe_allow_html=True
)


# ==================================================
# PAGE 1: OVERVIEW
# ==================================================

if page == "Overview":

    st.markdown("## 📊 Financial Overview")

    expenses = load_data()
    df = prepare_data(expenses)

    if df.empty:

        st.info(
            "No expenses found. Go to Add Expense to enter your first transaction."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:
            start_date = st.date_input(
                "Start Date",
                value=df["Date"].min().date(),
                key="overview_start"
            )

        with col2:
            end_date = st.date_input(
                "End Date",
                value=df["Date"].max().date(),
                key="overview_end"
            )

        selected_categories = st.multiselect(
            "Filter by Category",
            options=CATEGORIES,
            default=CATEGORIES
        )

        if start_date > end_date:
            st.error("Start date cannot be after end date.")
            filtered = df.iloc[0:0]

        else:
            filtered = df[
                (df["Date"].dt.date >= start_date) &
                (df["Date"].dt.date <= end_date) &
                (df["Category"].isin(selected_categories))
            ]

        total = get_total_expenses(filtered)
        average = get_average_daily_expense(filtered)

        highest = get_highest_expense(filtered)
        lowest = get_lowest_expense(filtered)

        st.markdown("### Expense Summary")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            metric_card("Total Expenses", money(total))

        with c2:
            metric_card("Average Daily Expense", money(average))

        with c3:
            metric_card(
                "Highest Transaction",
                money(highest["Amount"]) if highest else "₹0.00"
            )

        with c4:
            metric_card(
                "Lowest Transaction",
                money(lowest["Amount"]) if lowest else "₹0.00"
            )

        st.markdown("### Monthly Budget")

        budget_status = get_budget_status(
            expenses,
            st.session_state.monthly_budget
        )

        b1, b2, b3 = st.columns(3)

        with b1:
            metric_card(
                "Monthly Budget",
                money(budget_status["monthly_budget"])
            )

        with b2:
            metric_card(
                "Current Month Spending",
                money(budget_status["monthly_spending"])
            )

        with b3:
            metric_card(
                "Remaining Budget",
                money(budget_status["remaining"])
            )

        if budget_status["overspent"]:
            st.error(
                f"Budget exceeded by "
                f"{money(abs(budget_status['remaining']))}."
            )
        else:
            st.success("You are within your monthly budget.")

        if st.session_state.monthly_budget > 0:
            progress = min(
                budget_status["monthly_spending"] /
                st.session_state.monthly_budget,
                1.0
            )
            st.progress(progress)

        st.markdown("### Spending Charts")

        chart1, chart2 = st.columns(2)

        with chart1:

            st.markdown("#### Category-wise Spending")

            category_data = get_category_expenses(filtered)

            if not category_data.empty:

                fig, ax = plt.subplots(figsize=(7, 4))

                ax.bar(
                    category_data["Category"],
                    category_data["Amount"]
                )

                ax.set_ylabel("Amount (₹)")
                ax.tick_params(axis="x", rotation=35)
                ax.set_facecolor("#111827")
                fig.patch.set_facecolor("#111827")
                ax.tick_params(colors="white")
                ax.xaxis.label.set_color("white")
                ax.yaxis.label.set_color("white")

                st.pyplot(fig)
                plt.close(fig)

            else:
                st.info("No category data available.")

        with chart2:

            st.markdown("#### Daily Spending Trend")

            daily_data = get_daily_expenses(filtered)

            if not daily_data.empty:

                fig, ax = plt.subplots(figsize=(7, 4))

                ax.plot(
                    daily_data["Date"].astype(str),
                    daily_data["Amount"],
                    marker="o",
                    linewidth=2
                )

                ax.set_ylabel("Amount (₹)")
                ax.tick_params(axis="x", rotation=45)
                ax.set_facecolor("#111827")
                fig.patch.set_facecolor("#111827")
                ax.tick_params(colors="white")
                ax.xaxis.label.set_color("white")
                ax.yaxis.label.set_color("white")

                st.pyplot(fig)
                plt.close(fig)

            else:
                st.info("No daily data available.")

        st.markdown("### Recent Transactions")

        recent = filtered.sort_values(
            "Date",
            ascending=False
        ).head(10)

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# PAGE 2: ADD EXPENSE
# ==================================================

elif page == "Add Expense":

    st.markdown("## ➕ Add New Expense")

    with st.form("add_expense_form"):

        expense_date = st.date_input(
            "Expense Date",
            value=date.today()
        )

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            value=0.0,
            step=100.0
        )

        category = st.selectbox(
            "Category",
            CATEGORIES
        )

        description = st.text_input(
            "Description",
            placeholder="Example: Lunch, Bus ticket, Books..."
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Cash",
                "UPI",
                "Debit Card",
                "Credit Card",
                "Net Banking",
                "Other"
            ]
        )

        submitted = st.form_submit_button(
            "Save Expense",
            use_container_width=True
        )

        if submitted:

            if amount <= 0:
                st.error("Amount must be greater than zero.")

            else:

                try:

                    save_undo_snapshot()

                    transaction_id = add_expense(
                        expense_date,
                        amount,
                        category,
                        description,
                        payment_method
                    )

                    if transaction_id:
                        st.success(
                            f"Expense added successfully! ID: {transaction_id}"
                        )
                    else:
                        st.warning("Expense was not saved.")

                except Exception as error:
                    st.error(f"Unable to add expense: {error}")


# ==================================================
# PAGE 3: MANAGE EXPENSES
# ==================================================

elif page == "Manage Expenses":

    st.markdown("## 📝 Manage Transactions")

    expenses = load_data()
    df = prepare_data(expenses)

    if df.empty:

        st.info("No transactions available.")

    else:

        st.markdown("### All Transactions")

        st.dataframe(
            df.sort_values("Date", ascending=False),
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.markdown("### Search Transaction")

        search_id = st.text_input("Enter Transaction ID")

        if st.button("Search Transaction"):

            if search_id.strip():

                result = find_transaction(search_id.strip())

                if result:
                    st.success("Transaction found.")
                    st.json(result)
                else:
                    st.warning("Transaction not found.")

        st.divider()

        st.markdown("### Edit or Delete Transaction")

        transaction_ids = df["Transaction_ID"].astype(str).tolist()

        selected_id = st.selectbox(
            "Select Transaction ID",
            transaction_ids
        )

        selected_expense = get_expense_by_id(selected_id)

        if selected_expense is not None:

            if isinstance(selected_expense, pd.DataFrame):
                selected_expense = selected_expense.iloc[0].to_dict()

            elif hasattr(selected_expense, "to_dict"):
                selected_expense = selected_expense.to_dict()

            if isinstance(selected_expense, dict):

                with st.form("edit_expense_form"):

                    st.write(f"Editing: {selected_id}")

                    edit_date = st.date_input(
                        "Date",
                        value=pd.to_datetime(
                            selected_expense["Date"]
                        ).date()
                    )

                    edit_amount = st.number_input(
                        "Amount (₹)",
                        min_value=0.0,
                        value=float(selected_expense["Amount"]),
                        step=100.0
                    )

                    edit_category = st.selectbox(
                        "Category",
                        CATEGORIES,
                        index=(
                            CATEGORIES.index(selected_expense["Category"])
                            if selected_expense["Category"] in CATEGORIES
                            else 0
                        )
                    )

                    edit_description = st.text_input(
                        "Description",
                        value=str(selected_expense["Description"])
                    )

                    payment_methods = [
                        "Cash",
                        "UPI",
                        "Debit Card",
                        "Credit Card",
                        "Net Banking",
                        "Other"
                    ]

                    current_payment = selected_expense["Payment_Method"]

                    edit_payment = st.selectbox(
                        "Payment Method",
                        payment_methods,
                        index=(
                            payment_methods.index(current_payment)
                            if current_payment in payment_methods
                            else 0
                        )
                    )

                    update_button = st.form_submit_button(
                        "Update Transaction"
                    )

                    if update_button:

                        if edit_amount <= 0:
                            st.error("Amount must be greater than zero.")

                        else:

                            try:

                                save_undo_snapshot()

                                update_expense(
                                    selected_id,
                                    edit_date,
                                    edit_amount,
                                    edit_category,
                                    edit_description,
                                    edit_payment
                                )

                                st.success("Transaction updated successfully.")
                                st.rerun()

                            except Exception as error:
                                st.error(f"Update failed: {error}")

                if st.button(
                    "🗑️ Delete Selected Transaction"
                ):

                    try:

                        save_undo_snapshot()

                        delete_expense(selected_id)

                        st.success("Transaction deleted.")
                        st.rerun()

                    except Exception as error:
                        st.error(f"Delete failed: {error}")

            else:
                st.warning("Could not read the selected transaction.")

        else:
            st.warning("Selected transaction not found.")


# ==================================================
# PAGE 4: PENDING EXPENSES
# ==================================================

elif page == "Pending Expenses":

    st.markdown("## ⏳ Pending Expense Queue")

    st.write(
        "Transactions are processed in First In, First Out (FIFO) order."
    )

    with st.form("queue_expense_form"):

        queue_date = st.date_input(
            "Expense Date",
            value=date.today(),
            key="queue_date"
        )

        queue_amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            value=0.0,
            step=100.0,
            key="queue_amount"
        )

        queue_category = st.selectbox(
            "Category",
            CATEGORIES,
            key="queue_category"
        )

        queue_description = st.text_input(
            "Description",
            key="queue_description"
        )

        queue_payment = st.selectbox(
            "Payment Method",
            [
                "Cash",
                "UPI",
                "Debit Card",
                "Credit Card",
                "Net Banking",
                "Other"
            ],
            key="queue_payment"
        )

        queue_submit = st.form_submit_button(
            "Add to Pending Queue"
        )

        if queue_submit:

            if queue_amount <= 0:
                st.error("Amount must be greater than zero.")

            else:

                pending_expense = {
                    "date": queue_date,
                    "amount": queue_amount,
                    "category": queue_category,
                    "description": queue_description,
                    "payment_method": queue_payment
                }

                st.session_state.pending_queue.enqueue(
                    pending_expense
                )

                st.success("Expense added to pending queue.")

    st.divider()

    queue = st.session_state.pending_queue

    st.metric(
        "Pending Transactions",
        queue.size()
    )

    if not queue.is_empty():

        st.markdown("### Pending Transactions")

        st.dataframe(
            pd.DataFrame(queue.items),
            use_container_width=True,
            hide_index=True
        )

        if st.button("Process Next Expense"):

            pending = queue.items[0]

            try:

                save_undo_snapshot()

                transaction_id = add_expense(
                    pending["date"],
                    pending["amount"],
                    pending["category"],
                    pending["description"],
                    pending["payment_method"]
                )

                if transaction_id:

                    queue.dequeue()

                    st.success(
                        f"Processed successfully. ID: {transaction_id}"
                    )

                    st.rerun()

                else:
                    st.error("Could not process pending expense.")

            except Exception as error:
                st.error(f"Processing failed: {error}")

        if st.button("Clear Pending Queue"):

            st.session_state.pending_queue = Queue()

            st.success("Pending queue cleared.")
            st.rerun()

    else:
        st.info("Your pending queue is empty.")


# ==================================================
# PAGE 5: FINANCIAL ANALYTICS
# ==================================================

elif page == "Financial Analytics":

    st.markdown("## 📈 Financial Analytics")

    expenses = load_data()
    df = prepare_data(expenses)

    if df.empty:

        st.info("Add expenses to view financial analytics.")

    else:

        period = st.selectbox(
            "Choose Analytics",
            [
                "Daily",
                "Weekly",
                "Monthly",
                "Category-wise"
            ]
        )

        if period == "Daily":

            result = get_daily_expenses(df)
            x_column = "Date"

        elif period == "Weekly":

            result = get_weekly_expenses(df)
            x_column = "Week"

        elif period == "Monthly":

            result = get_monthly_expenses(df)
            x_column = "Month"

        else:

            result = get_category_expenses(df)
            x_column = "Category"

        st.markdown(f"### {period} Expenditure")

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True
        )

        if not result.empty:

            fig, ax = plt.subplots(figsize=(10, 4))

            ax.bar(
                result[x_column].astype(str),
                result["Amount"]
            )

            ax.set_xlabel(x_column)
            ax.set_ylabel("Amount (₹)")
            ax.tick_params(axis="x", rotation=35)
            ax.set_facecolor("#111827")
            fig.patch.set_facecolor("#111827")
            ax.tick_params(colors="white")
            ax.xaxis.label.set_color("white")
            ax.yaxis.label.set_color("white")

            st.pyplot(fig)
            plt.close(fig)

        st.divider()

        st.markdown("### Highest and Lowest Transactions")

        highest = get_highest_expense(df)
        lowest = get_lowest_expense(df)

        h1, h2 = st.columns(2)

        with h1:

            if highest:

                st.metric(
                    "Highest Expense",
                    money(highest["Amount"])
                )

                st.write(f"Category: {highest['Category']}")
                st.write(f"Description: {highest['Description']}")

        with h2:

            if lowest:

                st.metric(
                    "Lowest Expense",
                    money(lowest["Amount"])
                )

                st.write(f"Category: {lowest['Category']}")
                st.write(f"Description: {lowest['Description']}")

        st.divider()

        st.markdown("### Savings Analysis")

        savings = get_savings(
            st.session_state.monthly_income,
            df
        )

        s1, s2, s3 = st.columns(3)

        with s1:
            metric_card("Monthly Income", money(savings["income"]))

        with s2:
            metric_card("Total Expenses", money(savings["expenses"]))

        with s3:
            metric_card("Savings", money(savings["savings"]))

        if savings["savings"] < 0:
            st.error("Your expenses are higher than your income.")
        else:
            st.success("Your income is higher than your expenses.")

        st.divider()

        st.markdown("### Transactions Sorted by Amount")

        sorted_records = merge_sort(
            df.to_dict("records")
        )

        if sorted_records:

            st.dataframe(
                pd.DataFrame(sorted_records),
                use_container_width=True,
                hide_index=True
            )

    st.divider()

    st.markdown("### 📥 Download Financial Reports")

    st.write(
        "Download your expense records for offline use or project reporting."
    )

    csv_data = generate_csv_report(expenses)

    pdf_data = generate_pdf_report(
        expenses,
        monthly_income=st.session_state.monthly_income,
        monthly_budget=st.session_state.monthly_budget
    )

    download_col1, download_col2 = st.columns(2)

    with download_col1:
        st.download_button(
            label="📄 Download CSV Report",
            data=csv_data,
            file_name="FinTrack_Expense_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with download_col2:
        st.download_button(
            label="📕 Download PDF Report",
            data=pdf_data,
            file_name="FinTrack_Expense_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# ==================================================
# PAGE 6: MONTHLY REPORT
# ==================================================

elif page == "Monthly Report":

    expenses = load_data()

    show_monthly_report(
        expenses,
        monthly_income=st.session_state.monthly_income,
        monthly_budget=st.session_state.monthly_budget
    )

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748b; padding:10px;">
        FinTrack | Personal Expense Tracker and Financial Analytics
        <br>
        Built using Python, Streamlit, Pandas, NumPy and Matplotlib
    </div>
    """,
    unsafe_allow_html=True
)
