# 🤖 AI Data Analysis Assistant

An intelligent AI-powered Data Analysis Assistant built with **Python**, **Pandas**, and **Google Gemini**. Load a CSV dataset, ask questions in natural language, and receive AI-generated insights instantly.

---

## 🚀 Features

- 📂 Load CSV datasets
- 📊 Analyze structured tabular data
- 🤖 Ask questions in natural language
- 🧠 AI-powered responses using Google Gemini
- 📈 Displays dataset summary
- 🔄 Supports multiple questions in one session
- ⚠️ Handles invalid input and API errors gracefully
- 🏗️ Modular and scalable project structure

---

## 🛠️ Tech Stack

- Python 3
- Pandas
- Google Gemini API
- python-dotenv
- CSV
- VS Code

---

## 📁 Project Structure

```text
ai-data-analysis-assistant/
│
├── data/
│    sample.csv
│ 
│
├── src/
│   ├── main.py
│   ├── csv_reader.py
│   ├── analyzer.py
│   ├── prompt_builder.py
│   └── ai_client.py
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ai-data-analysis-assistant.git
cd ai-data-analysis-assistant
```

---

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

#### Windows

```bash
.\venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the Application

```bash
cd src
python main.py
```

---

## 💻 Example Output

```text
==========================================
🤖 AI Data Analysis Assistant
==========================================

Dataset Loaded:
employees.csv

Rows: 10
Columns: 6

Question:
Which department has the highest average salary?

Answer:
The IT department has the highest average salary,
with an average of approximately $82,666.67.

==========================================
```

---

## 💬 Example Questions

### Employee Dataset

- Which department has the highest average salary?
- Who earns the highest salary?
- Which city has the most employees?
- How many employees work in IT?
- What is the average experience?

### Sales Dataset

- Which product generated the highest revenue?
- Which month had the highest sales?
- Which category sold the most units?
- What are the total sales?

### Student Dataset

- Who scored the highest marks?
- What is the average attendance?
- Which student performed the best?

### Weather Dataset

- Which city recorded the highest temperature?
- What was the average humidity?
- Which city had the highest rainfall?

---

## 🔄 Workflow

```text
          User
            │
            ▼
     Load CSV Dataset
            │
            ▼
     Read using Pandas
            │
            ▼
    Dataset Analyzer
            │
            ▼
     Prompt Builder
            │
            ▼
    Google Gemini API
            │
            ▼
     AI-generated Answer
            │
            ▼
     Display Response
```

---

## 📚 Learning Outcomes

This project demonstrates:

- Reading CSV files using Pandas
- Data preprocessing and analysis
- Prompt Engineering
- Google Gemini API Integration
- Environment Variable Management
- Modular Python Architecture
- Error Handling
- AI-assisted Data Analysis

---

## 🔮 Future Improvements

- 🌐 Streamlit Web Interface
- 📈 Data Visualization (Matplotlib)
- 📄 Export Analysis Reports (PDF)
- 💬 Conversation History
- 📊 Smart DataFrame Filtering
- 📁 Excel (.xlsx) Support
- 📤 Drag & Drop CSV Upload
- 📥 Download AI Analysis

---

## 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Show Your Support

If you found this project helpful, please consider giving it a **⭐ Star** on GitHub!

---

## 👨‍💻 Author

**Chaitanya Ramisetti**

Passionate about **AI Engineering, Python, Backend Development, and AI Automation**.

GitHub: https://github.com/chaitanyaramisetti4589-gif
