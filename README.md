# 💰 AI Personal Finance Assistant

An AI-powered personal finance management application built using **Python, LangChain, Groq LLM, and Streamlit**. The application helps users track income and expenses, analyze spending patterns, calculate savings, and receive personalized budget recommendations through a natural language AI assistant.

## 📌 Project Overview

Managing personal finances manually can be time-consuming. Individuals often struggle to track their monthly income, daily expenses, savings, and spending habits.

The AI Personal Finance Assistant simplifies this process by allowing users to record their financial transactions, automatically categorize expenses, generate monthly summaries, and interact with an AI-powered chatbot to understand their financial situation.

The application integrates **LangChain with Groq LLM** to process natural language questions and generate meaningful financial insights based on calculated financial data.

## ✨ Key Features

- **Income Tracking:** Record and monitor monthly income.
- **Expense Tracking:** Add and manage daily expenses.
- **Automatic Expense Categorization:** Categorize expenses into Food, Transport, Housing, Healthcare, Entertainment, and Other.
- **Monthly Financial Summary:** Calculate total income, expenses, and remaining balance.
- **Savings Analysis:** Understand how much money remains after expenses.
- **Spending Pattern Analysis:** Identify the highest-spending categories.
- **Budget Recommendations:** Generate personalized suggestions to control spending.
- **AI Financial Chatbot:** Ask financial questions using natural language.
- **Financial Report Generation:** Generate structured financial reports using Pydantic.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Expense visualization |
| LangChain | LLM integration and workflow development |
| Groq LLM | Natural language processing and financial insights |
| Pydantic | Structured financial report generation |
| Streamlit | Interactive web application |
| CSV | Financial transaction storage |

## 🏗️ Project Architecture

1. **Data Input:** Users enter income and expense transactions.
2. **Data Processing:** Pandas processes and analyzes financial records.
3. **Expense Categorization:** Transactions are automatically assigned to categories.
4. **Financial Analysis:** Python functions calculate income, expenses, savings, and spending patterns.
5. **LangChain Integration:** Financial information is passed to the LLM through prompt templates.
6. **AI Insights:** Groq LLM generates financial explanations and budget recommendations.
7. **Structured Output:** Pydantic validates and organizes financial reports.
8. **Streamlit Interface:** Users interact with the application through a web-based dashboard.

## 📂 Project Structure

```text
AI-Personal-Finance-Assistant/
│
├── app.py
├── expenses.csv
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

*Note: Update the structure according to your actual project files.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Personal-Finance-Assistant.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Personal-Finance-Assistant
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

Windows:
```bash
venv\Scripts\activate
```

### 4. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Sample Financial Analysis

The application analyzes sample financial transactions and generates the following summary:

| Financial Metric | Amount |
|---|---:|
| Total Income | ₹35,000 |
| Total Expenses | ₹18,350 |
| Remaining Balance | ₹16,650 |
| Highest Spending Category | Housing |
| Housing Expenses | ₹9,200 |

### Expense Distribution

- Housing: ₹9,200
- Food: ₹3,750
- Entertainment: ₹2,500
- Transport: ₹1,800
- Healthcare: ₹700
- Other: ₹400

**Key Insight:** Housing represents the highest spending category, accounting for approximately 50% of total expenses.

## 🤖 AI Financial Assistant – Example Questions

Users can interact with the chatbot using natural language questions such as:

- What is my total monthly income?
- How much money did I spend this month?
- Which category has the highest spending?
- How much money is remaining?
- Analyze my monthly expenses.
- Suggest a suitable monthly budget.
- How can I increase my savings?
- Generate my monthly financial report.

## 📈 Future Enhancements

- Integration with a SQL database for persistent transaction storage.
- User authentication and personalized financial dashboards.
- Upload bank statements in CSV or Excel format.
- Advanced spending predictions using Machine Learning.
- Monthly financial report downloads in PDF format.
- Interactive charts and financial trend analysis.
- Integration with additional LLM providers.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building LLM-powered applications using LangChain.
- Integrating Groq LLM with Python.
- Creating custom tools using LangChain.
- Implementing Prompt Templates and RunnableSequence (LCEL).
- Generating structured outputs using Pydantic.
- Performing financial data analysis using Pandas.
- Developing interactive applications using Streamlit.
- Building natural language interfaces for real-world applications.

## 👩‍💻 Author

**Sai Pallavi Parupathi**




