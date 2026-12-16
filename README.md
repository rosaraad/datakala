# 🔍 Product Information Extraction

Product Information Extraction is an AI-powered application designed to transform unstructured Persian customer reviews into structured product data using **Google Gemini**.

The system identifies key product information, including product names, categories, specifications, and prices, and converts them into structured JSON output.

Beyond information extraction, the project includes an evaluation pipeline based on **LLM-as-a-Judge**, where a language model compares predicted results against manually prepared ground-truth data. Evaluation metrics are then calculated independently using Python.

## 🌐 Live Demo

[Product Information Extraction](https://product-information-extraction.onrender.com/)

## ✨ Key Features

- Extract structured information from Persian customer reviews.
- Identify complete product names using brand and model information.
- Extract product categories and explicitly mentioned specifications.
- Identify prices, including numbers written in Persian words.
- Convert extracted information into structured JSON using Pydantic.
- Handle incomplete or ambiguous information without guessing.
- Process multiple reviews using batch processing.
- Evaluate extraction quality using an LLM-as-a-Judge approach.
- Calculate evaluation metrics independently using Python.
- Provide a web interface powered by FastAPI.

## 🛠️ Built With

- Python
- FastAPI
- Google Gemini API
- Pydantic
- JSON
- HTML, CSS, JavaScript

## 🔄 Extraction Workflow

The extraction pipeline transforms raw customer reviews into structured product information.

```text
Customer Reviews
       ↓
Text Preprocessing
       ↓
Prompt Engineering
       ↓
Google Gemini
       ↓
Structured Information Extraction
       ↓
Pydantic Validation
       ↓
JSON Output
```

Each review is processed to extract four main fields:

| Field | Description |
|---|---|
| `product_name` | Complete product name, including brand and model |
| `category` | Product category |
| `specifications` | Explicitly mentioned product features |
| `price` | Extracted numeric price |

The extraction process follows predefined instructions to avoid generating unsupported information and to handle missing values appropriately.

## 📊 Model Evaluation

The extraction pipeline is evaluated against manually prepared **ground-truth data** using an **LLM-as-a-Judge** approach.

Instead of relying on exact string matching, Google Gemini acts as an evaluator and compares the actual and predicted information semantically.

The judge evaluates:

- **Product Name:** Checks whether the extracted brand and model are correct.
- **Category:** Checks the correctness of the predicted product category.
- **Price:** Compares numerical price values.
- **Specifications:** Matches actual and predicted specifications individually using their indices, accounting for semantic equivalence.

### Evaluation Metrics

After obtaining the judge's evaluation results, all metrics are calculated independently using Python.

**Field Accuracy**

Measures the percentage of correctly extracted values for each individual field, including product name, category, and price.

**Exact Match Accuracy**

Measures the percentage of samples where all evaluated fields and specifications are completely correct.

**Precision**

Measures how many of the predicted specifications are correct.

**Recall**

Measures how many of the actual specifications were successfully extracted.

**F1-score**

Calculates the harmonic mean of Precision and Recall to provide a balanced measure of specification extraction performance.

### Evaluation Process

```text
Ground Truth + Model Predictions
              ↓
       LLM-as-a-Judge
              ↓
    Semantic Comparison
              ↓
       Judge Results
              ↓
      Python Evaluation
              ↓
   Precision / Recall / F1
              ↓
       Evaluation Report
```

The final evaluation report is saved as `outputs/evaluation_report.json`.

*Note: Since an LLM is used as the semantic judge, evaluation results may be influenced by the judge model's interpretation.*

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/rosaraad/product-information-extraction.git
cd product-information-extraction
```

**2. Create a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
uvicorn app.main:app --reload
```

Open the application at:

```text
http://127.0.0.1:8000
```

A Google Gemini API key is required to perform extraction.

## 📁 Project Structure

```text
product-information-extraction/
├── app/
│   ├── main.py
│   ├── product.py
│   ├── services/
│   │   ├── export.py
│   │   ├── generation.py
│   │   └── preprocessing.py
│   ├── static/
│   └── templates/
├── data/
│   └── product_comments.json
├── notebooks/
│   └── product_extraction.ipynb
├── outputs/
│   ├── evaluation_report.json
│   └── extracted_products.json
├── README.md
└── requirements.txt
```

## 👩‍💻 Author

**Rosa Raad**

[GitHub](https://github.com/rosaraad) · [LinkedIn](https://www.linkedin.com/in/rosa-raad/) · [Kaggle](https://www.kaggle.com/rosaraad)