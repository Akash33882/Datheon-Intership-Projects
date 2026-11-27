# 🤖 Structured LLM Prompt Pipeline & JSON Extractor

### Datheon Internship — Task 1

A Python-based Generative AI application that uses **Google Gemini API** to extract structured information from unstructured text documents using prompt engineering.

The project aims to transform raw invoice text into machine-readable JSON, with Pydantic validation to ensure consistent and reliable data extraction.

## 📌 Project Overview

Unstructured documents such as invoices, receipts, and resumes often contain valuable information in plain text.

Manually extracting information from these documents can be time-consuming and error-prone.

This project demonstrates how **Large Language Models (LLMs)** can automate information extraction using reusable prompt templates and structured output techniques.

### 🎯 Objectives

- Integrate Google Gemini API with Python.
- Develop reusable, parameterized prompt templates.
- Extract important fields from unstructured invoice text.
- Generate structured JSON responses.
- Handle missing information without inventing data.
- Validate extracted data using Pydantic.
- Implement basic API error handling.

## 🛠️ Technology Stack

| Technology        | Purpose                            |
| ----------------- | ---------------------------------- |
| Python 3          | Core programming language          |
| Google Gemini API | LLM-powered information extraction |
| Google GenAI SDK  | API integration                    |
| Pydantic          | JSON schema and data validation    |
| python-dotenv     | Environment variable management    |
| JSON              | Structured data representation     |
| VS Code           | Development environment            |

## ⚙️ How It Works

The application follows a simple extraction pipeline:

```text
Unstructured Invoice Text
          |
          v
   Prompt Template
          |
          v
    Gemini API
          |
          v
   Extracted Fields
          |
          v
   Structured JSON
          |
          v
  Pydantic Validation
          |
          v
    Final Output
```

**Note:** JSON schema enforcement and Pydantic validation are planned development stages.

## 📂 Project Structure

```text
Task-1-Structured-LLM-Pipeline/
|
|-- main.py
|-- schema.py              # Planned
|-- requirements.txt
|-- .env                   # Not uploaded to GitHub
|-- .gitignore
|-- README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Replace the placeholders with your actual GitHub repository details.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install google-genai pydantic python-dotenv
```

Alternatively, if `requirements.txt` is available:

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the root directory.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Generate an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Security:** Never commit your `.env` file or API key to GitHub.

### 5. Run the application

```bash
python main.py
```

## 📝 Example Input

```text
Rahul purchased a laptop for Rs. 55000.
```

## 📤 Current Extraction Output

```text
Customer name: Rahul
Product: laptop
Store: [Not Provided]
Price: Rs. 55000
Purchase date: [Not Provided]
Email: [Not Provided]
Invoice number: [Not Provided]
```

The LLM correctly identifies available information and reports missing fields without inventing values.

## 🎯 Target JSON Output

The next development stage will produce a structured response:

```json
{
  "customer_name": "Rahul",
  "product": "laptop",
  "store": null,
  "price": 55000,
  "purchase_date": null,
  "email": null,
  "invoice_number": null
}
```

Missing information is represented using `null`, while prices are converted into numerical values.

## ✅ Development Progress

- [x] Python project environment setup
- [x] Gemini API integration
- [x] Basic LLM prompting
- [x] Invoice information extraction
- [x] Handling missing information through prompts
- [ ] Enforcing JSON response format
- [ ] Pydantic schema validation
- [ ] Reusable end-to-end extraction pipeline
- [ ] Multiple input test cases
- [ ] Final error handling and testing

## 📚 Key Learning Outcomes

Through this project, I am gaining practical experience in:

- Integrating LLM APIs with Python applications.
- Designing effective prompts for information extraction.
- Understanding structured and unstructured data.
- Working with JSON and Python dictionaries.
- Building reusable functions and modular pipelines.
- Validating AI-generated information.
- Handling API errors and missing data.

## 🔮 Future Improvements

Potential enhancements include:

- Extracting information from PDF invoices.
- Supporting resumes and other documents.
- Processing multiple invoices in batches.
- Exporting extracted information to CSV or Excel.
- Building a simple Streamlit interface.
- Improving extraction accuracy through additional validation and testing.

## 🎓 Internship Information

**Program:** Datheon Internship

**Assignment:** Task 1 — Structured LLM Prompt Pipeline & JSON Extractor

**Difficulty:** Beginner

**Domain:** Generative AI / Python Development

**Project Type:** LLM Integration and Structured Data Extraction

## 👨‍💻 Author

**Akash**

B.Tech — Artificial Intelligence & Data Science

Interested in Python, Machine Learning, Data Science, and Generative AI.

---

⭐ This project is being developed as part of my hands-on learning experience during the Datheon internship.
