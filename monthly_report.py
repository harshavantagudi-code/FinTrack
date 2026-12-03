
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from analytics import (
    prepare_data,
    get_category_expenses,
    get_highest_expense,
    get_lowest_expense
)

from report_generator import (
    generate_csv_report,
    generate_pdf_report
)


def show_monthly_report(expenses, monthly_income, monthly_budget):
    """Display a detailed report for a selected month."""

    df = prepare_data(expenses)

    st.markdown("## 📅 Monthly Financial Report")

    if df.empty:
        st.info("No expense records available. Add expenses first.")
        return

    # Available months from recorded transactions
    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    available_months = sorted(
        df["Month"].unique().tolist(),
        reverse=True
    )

    current_month = pd.Timestamp.today().strftime("%Y-%m")

    if current_month not in available_months:
        available_months.insert(0, current_month)

    selected_month = st.selectbox(
        "Select Month",
        available_months,
        key="monthly_report_month"
    )

    # Filter selected month
    monthly_df = df[df["Month"] == selected_month].copy()

    total_expenses = float(monthly_df["Amount"].sum())

    income = float(monthly_income)
    budget = float(monthly_budget)

    savings = income - total_expenses
    remaining_budget = budget - total_expenses

    transaction_count = len(monthly_df)

    st.divider()

    # Summary cards
    st.markdown("### Monthly Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Expenses",
        f"₹{total_expenses:,.2f}"
    )

    c2.metric(
        "Monthly Income",
        f"₹{income:,.2f}"
    )

    c3.metric(
        "Savings",
        f"₹{savings:,.2f}"
    )

    c4.metric(
        "Transactions",
        transaction_count
    )

    st.divider()

    # Budget comparison
    st.markdown("### Budget vs Actual Spending")

    b1, b2 = st.columns(2)

    with b1:
        st.metric(
            "Monthly Budget",
            f"₹{budget:,.2f}"
        )

    with b2:
        st.metric(
            "Remaining Budget",
            f"₹{remaining_budget:,.2f}",
            delta=(
                f"₹{remaining_budget:,.2f}"
                if remaining_budget >= 0
                else f"-₹{abs(remaining_budget):,.2f}"
            )
        )

    if remaining_budget < 0:
        st.error(
            f"Budget exceeded by ₹{abs(remaining_budget):,.2f}."
        )
    else:
        st.success("Spending is within the monthly budget.")

    if budget > 0:
        st.progress(
            min(total_expenses / budget, 1.0)
        )
    else:
        st.info("Set a monthly budget greater than zero to view progress.")

    if savings < 0:
        st.warning("Your recorded expenses are higher than your monthly income.")
    else:
        st.success("Your income is higher than your recorded expenses.")

    st.divider()

    # Category analysis
    st.markdown("### Category-wise Spending")

    category_data = get_category_expenses(monthly_df)

    if not category_data.empty:

        left, right = st.columns(2)

        with left:
            st.dataframe(
                category_data,
                use_container_width=True,
                hide_index=True
            )

        with right:
            fig, ax = plt.subplots(figsize=(6, 4))

            ax.pie(
                category_data["Amount"],
                labels=category_data["Category"],
                autopct="%1.1f%%",
                startangle=90
            )

            ax.set_title("Monthly Expense Distribution")

            st.pyplot(fig)
            plt.close(fig)

    else:
        st.info("No category expenses for this month.")

    st.divider()

    # Highest and lowest expenses
    st.markdown("### Highest and Lowest Transactions")

    highest = get_highest_expense(monthly_df)
    lowest = get_lowest_expense(monthly_df)

    h1, h2 = st.columns(2)

    with h1:
        if highest:
            st.metric(
                "Highest Expense",
                f"₹{float(highest['Amount']):,.2f}"
            )
            st.write(f"Category: {highest['Category']}")
            st.write(f"Description: {highest['Description']}")

    with h2:
        if lowest:
            st.metric(
                "Lowest Expense",
                f"₹{float(lowest['Amount']):,.2f}"
            )
            st.write(f"Category: {lowest['Category']}")
            st.write(f"Description: {lowest['Description']}")

    st.divider()

    # Transaction table
    st.markdown("### Monthly Transactions")

    display_columns = [
        column for column in [
            "Transaction_ID",
            "Date",
            "Amount",
            "Category",
            "Description",
            "Payment_Method"
        ]
        if column in monthly_df.columns
    ]

    st.dataframe(
        monthly_df[display_columns].sort_values(
            "Date",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Downloads
    st.markdown("### 📥 Download Monthly Report")

    report_columns = [
        column for column in [
            "Transaction_ID",
            "Date",
            "Amount",
            "Category",
            "Description",
            "Payment_Method"
        ]
        if column in monthly_df.columns
    ]

    report_data = monthly_df[report_columns].drop(
        columns=["Month"],
        errors="ignore"
    )

    csv_data = generate_csv_report(report_data)

    pdf_data = generate_pdf_report(
        report_data,
        monthly_income=income,
        monthly_budget=budget
    )

    download1, download2 = st.columns(2)

    with download1:
        st.download_button(
            "📄 Download Monthly CSV",
            data=csv_data,
            file_name=f"FinTrack_{selected_month}_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

    with download2:
        st.download_button(
            "📕 Download Monthly PDF",
            data=pdf_data,
            file_name=f"FinTrack_{selected_month}_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )
