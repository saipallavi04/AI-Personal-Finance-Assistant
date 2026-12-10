import os
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from pydantic import BaseModel, Field

st.set_page_config(page_title="AI Personal Finance Assistant", page_icon="💰", layout="wide")
st.title("💰 AI Personal Finance Assistant")
st.write("Upload your transactions or use the sample dataset to understand your monthly spending.")

# Read API key from Streamlit secrets or environment variable.
try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

def sample_data():
    data = {
        "Date": [
            "2026-11-01", "2026-11-02", "2026-11-03", "2026-11-04",
            "2026-11-05", "2026-11-06", "2026-11-07", "2026-11-08",
            "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12"
        ],
        "Description": [
            "Salary", "Grocery shopping", "Petrol", "Restaurant",
            "Electricity bill", "Movie", "Bus ticket", "Online shopping",
            "House rent", "Medical expenses", "Mobile recharge", "Food delivery"
        ],
        "Amount": [35000, 2500, 1500, 800, 1200, 500, 300, 2000, 8000, 700, 400, 450],
        "Type": [
            "Income", "Expense", "Expense", "Expense", "Expense", "Expense",
            "Expense", "Expense", "Expense", "Expense", "Expense", "Expense"
        ]
    }
    return pd.DataFrame(data)

def categorize_expense(description):
    description = str(description).lower()
    if any(w in description for w in ["grocery", "food", "restaurant", "delivery"]):
        return "Food"
    if any(w in description for w in ["petrol", "bus", "train", "taxi", "fuel"]):
        return "Transport"
    if any(w in description for w in ["rent", "electricity", "water"]):
        return "Housing"
    if any(w in description for w in ["medical", "hospital", "medicine"]):
        return "Healthcare"
    if any(w in description for w in ["movie", "shopping", "entertainment"]):
        return "Entertainment"
    if "salary" in description:
        return "Income"
    return "Other"

uploaded_file = st.file_uploader("Upload your expenses CSV", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.info("No CSV uploaded. Showing the notebook's sample transactions.")
    df = sample_data()

required_columns = {"Date", "Description", "Amount", "Type"}
if not required_columns.issubset(df.columns):
    st.error("CSV must contain these columns: Date, Description, Amount, Type.")
    st.stop()

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df["Type"] = df["Type"].astype(str).str.strip().str.title()
df = df.dropna(subset=["Date", "Description", "Amount"])
df = df[df["Type"].isin(["Income", "Expense"])].copy()
if df.empty:
    st.warning("No valid Income or Expense transactions found.")
    st.stop()

df["Category"] = df["Description"].apply(categorize_expense)

# Optional month filter
available_months = sorted(df["Date"].dt.to_period("M").astype(str).unique())
selected_month = st.selectbox("Select month", available_months)
month_df = df[df["Date"].dt.to_period("M").astype(str) == selected_month].copy()

income = float(month_df.loc[month_df["Type"] == "Income", "Amount"].sum())
expenses = float(month_df.loc[month_df["Type"] == "Expense", "Amount"].sum())
balance = income - expenses
category_summary = (
    month_df[month_df["Type"] == "Expense"]
    .groupby("Category")["Amount"].sum().sort_values(ascending=False)
)
category_data = {k: float(v) for k, v in category_summary.items()}
highest_category = category_summary.index[0] if not category_summary.empty else "None"
highest_amount = float(category_summary.iloc[0]) if not category_summary.empty else 0.0
financial_data = {
    "month": selected_month,
    "total_income": income,
    "total_expenses": expenses,
    "remaining_balance": balance
}

st.subheader("Monthly overview")
c1, c2, c3 = st.columns(3)
c1.metric("Total income", f"₹{income:,.2f}")
c2.metric("Total expenses", f"₹{expenses:,.2f}")
c3.metric("Remaining balance", f"₹{balance:,.2f}")

left, right = st.columns(2)
with left:
    st.subheader("Transactions")
    st.dataframe(month_df, use_container_width=True)
with right:
    st.subheader("Spending by category")
    if not category_summary.empty:
        st.bar_chart(category_summary)
    else:
        st.info("No expense transactions for this month.")

st.download_button(
    "Download filtered transactions",
    data=month_df.to_csv(index=False).encode("utf-8"),
    file_name=f"transactions_{selected_month}.csv",
    mime="text/csv"
)

# LangChain tools from the notebook, now using the selected month's data.
@tool
def calculate_expenses():
    """Calculate total income, expenses and remaining balance for the selected month."""
    return {
        "income": round(income, 2),
        "expenses": round(expenses, 2),
        "balance": round(balance, 2)
    }

@tool
def highest_spending_category():
    """Return the category with the highest expenses for the selected month."""
    return {
        "highest_category": highest_category,
        "amount": round(highest_amount, 2)
    }

class FinanceReport(BaseModel):
    total_income: float = Field(description="Total income for the selected month")
    total_expenses: float = Field(description="Total expenses for the selected month")
    remaining_balance: float = Field(description="Income minus expenses")
    highest_spending_category: str = Field(description="Category with highest expenses")
    recommendations: list[str] = Field(description="Practical budget recommendations")

st.divider()
st.subheader("Ask your AI Finance Assistant")

if not GROQ_API_KEY:
    st.warning("Add your Groq API key to Streamlit secrets or the GROQ_API_KEY environment variable to enable AI features.")
else:
    try:
        model = ChatGroq(
            model="openai/gpt-oss-120b",
            api_key=GROQ_API_KEY,
            temperature=0
        )

        prompt = PromptTemplate.from_template("""
You are an AI Personal Finance Assistant.
Use only the financial information below. Do not invent transactions or amounts.
Month: {month}
Financial summary: {financial_data}
Expense categories: {category_data}
User question: {question}

Explain clearly in simple language. Amounts are in Indian Rupees.
If suggesting a budget, make it realistic and explain that it is a suggestion.
""")
        chain = prompt | model

        question = st.text_input(
            "Enter your question",
            placeholder="Which category has the highest spending?"
        )
        if st.button("Ask assistant", type="primary") and question.strip():
            with st.spinner("Analyzing your finances..."):
                # Invoke the LangChain tools and pass their real results into the prompt.
                tool_summary = calculate_expenses.invoke({})
                tool_highest = highest_spending_category.invoke({})
                context = {
                    **financial_data,
                    "tool_calculation": tool_summary,
                    "tool_highest_category": tool_highest
                }
                answer = chain.invoke({
                    "month": selected_month,
                    "financial_data": context,
                    "category_data": category_data,
                    "question": question
                })
            st.markdown(answer.content)

        st.subheader("Generate structured financial report")
        if st.button("Generate report"):
            with st.spinner("Generating report..."):
                structured_model = model.with_structured_output(FinanceReport)
                report_prompt = PromptTemplate.from_template("""
Create a financial report for {month}.
Financial data: {financial_data}
Category totals: {category_data}
Return accurate totals and practical recommendations. Do not invent data.
""")
                report_chain = report_prompt | structured_model
                report = report_chain.invoke({
                    "month": selected_month,
                    "financial_data": financial_data,
                    "category_data": category_data
                })
            st.metric("Highest spending category", report.highest_spending_category)
            st.write("**Recommendations**")
            for item in report.recommendations:
                st.write(f"- {item}")
            st.json(report.model_dump())

    except Exception as e:
        st.error(f"Could not run the Groq/LangChain model: {e}")
        st.caption("Check your API key, model availability, and installed package versions.")
