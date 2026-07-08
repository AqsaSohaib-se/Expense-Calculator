import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="Expense Calculator",
    layout="wide"
)


st.markdown("""
<style>
.main{
    padding-top:20px;
}
.stButton>button{
    width:100%;
    border-radius:10px;
}
div[data-testid="metric-container"]{
    border:1px solid #ddd;
    padding:15px;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)


st.title("Monthly Expense Calculator")
st.write("Track your income and expenses easily.")

st.divider()


if "expenses" not in st.session_state:
    st.session_state.expenses = []


st.sidebar.header("Income")

income = st.sidebar.number_input(
    "Monthly Income (Rs.)",
    min_value=0.0,
    step=100.0
)

st.sidebar.write(f"Income: **Rs. {income:,.2f}**")


st.subheader(" Add New Expense")

col1, col2 = st.columns(2)

with col1:
    expense_name = st.text_input("Expense Name")

with col2:
    expense_amount = st.number_input(
        "Expense Amount",
        min_value=0.0,
        step=50.0
    )

if st.button("Add Expense"):

    if expense_name.strip() == "":
        st.warning("Enter expense name.")

    elif expense_amount <= 0:
        st.warning("Expense amount must be greater than zero.")

    else:
        st.session_state.expenses.append(
            {
                "Expense": expense_name,
                "Amount": expense_amount
            }
        )

        st.success("Expense Added Successfully!")

st.divider()

if len(st.session_state.expenses) > 0:

    st.subheader("Expense List")

    for i, item in enumerate(st.session_state.expenses):

        c1, c2, c3 = st.columns([5,2,1])

        with c1:
            st.write(item["Expense"])

        with c2:
            st.write(f"Rs. {item['Amount']:,.2f}")

        with c3:
            if st.button("❌", key=i):
                st.session_state.expenses.pop(i)
                st.rerun()

    df = pd.DataFrame(st.session_state.expenses)

    total_expense = df["Amount"].sum()

    remaining = income - total_expense

    if income > 0:
        saving_percentage = (remaining / income) * 100
    else:
        saving_percentage = 0

    st.divider()

    st.subheader("Summary")

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric(
            "Total Expense",
            f"Rs. {total_expense:,.2f}"
        )

    with m2:
        st.metric(
            "Remaining",
            f"Rs. {remaining:,.2f}"
        )

    with m3:
        st.metric(
            "Savings",
            f"{saving_percentage:.2f}%"
        )

    if remaining < 0:
        st.error("Expenses are greater than income.")
    else:
        st.success("Budget is under control.")

    st.divider()


    st.subheader("Expense Distribution")

    fig1, ax1 = plt.subplots()

    ax1.pie(
        df["Amount"],
        labels=df["Expense"],
        autopct="%1.1f%%",
        startangle=90
    )

    ax1.axis("equal")

    st.pyplot(fig1)

    st.divider()

        
    st.subheader("Expense Comparison")

    fig2, ax2 = plt.subplots()

    ax2.bar(
        df["Expense"],
        df["Amount"]
    )

    ax2.set_xlabel("Expense")
    ax2.set_ylabel("Amount (Rs.)")
    ax2.set_title("Expense Comparison")

    plt.xticks(rotation=25)

    st.pyplot(fig2)

    st.divider()

    
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Expense Report",
        data=csv,
        file_name="Expense_Report.csv",
        mime="text/csv"
    )

    st.divider()

    if st.button("Clear All Expenses"):

        st.session_state.expenses.clear()

        st.success("All expenses removed successfully!")

        st.rerun()

else:

    st.info("No expenses added yet.")

    st.write(
        "Enter an expense name and amount above, then click **Add Expense** to start tracking your spending."
    )