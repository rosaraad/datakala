# 🔍 Datakala

Datakala is an AI-powered application designed to transform unstructured Persian customer reviews into structured product data using **Google Gemini**.

The system identifies key product information, including product names, categories, specifications, and prices, and converts them into structured JSON output.

Beyond information extraction, the project includes an evaluation pipeline based on **LLM-as-a-Judge**, where a language model compares predicted results against manually prepared ground-truth data. Evaluation metrics are calculated independently using Python.

## 🌐 Live Demo

[Product Information Extraction](https://product-information-extraction.onrender.com/)

## 📸 Preview

![Datakala Preview](./assets/desktop-preview.png)

## 🎥 Demo

![Datakala Demo](./assets/demo.gif)

## ✨ Features

- Extract structured information from Persian customer reviews.
- Identify complete product names using brand and model information.
- Extract product categories and explicitly mentioned specifications.
- Identify prices, including numbers written in Persian words.
- Convert extracted information into structured JSON using Pydantic.
- Handle incomplete or ambiguous information without guessing.
- Evaluate extraction quality using an LLM-as-a-Judge approach.
- Calculate evaluation metrics independently using Python.
- Automated tests for core application components and API endpoints.

## 🛠️ Built With

- Python
- FastAPI
- Google Gemini API
- Pydantic
- JSON
- HTML, CSS, JavaScript
- Pytest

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
├── assets/
│   └── demo.gif
│   └── desktop-preview.png
├── data/
│   └── product_comments.json
├── notebooks/
│   └── product_extraction.ipynb
├── outputs/
│   ├── evaluation_report.json
│   └── extracted_products.json
├── tests/
│   ├── test_preprocessing.py
│   ├── test_product.py
│   ├── test_export.py
│   ├── test_generation.py
│   └── test_main.py
├── README.md
└── requirements.txt
```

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

| Field            | Description                                      |
| ---------------- | ------------------------------------------------ |
| `product_name`   | Complete product name, including brand and model |
| `category`       | Product category                                 |
| `specifications` | Explicitly mentioned product features            |
| `price`          | Extracted numeric price or price range           |

The extraction process follows predefined instructions to avoid generating unsupported information and to handle missing values appropriately.

## 📊 Model Evaluation

The extraction pipeline was evaluated on **30 manually annotated samples** using an **LLM-as-a-Judge** approach.

Instead of relying solely on exact string matching, Google Gemini acts as an evaluator and compares the ground-truth and predicted information semantically.

The judge evaluates:

- **Product Name:** Checks whether the extracted brand and model are correct.
- **Category:** Checks the correctness of the predicted product category.
- **Price:** Compares numerical price values.
- **Specifications:** Matches actual and predicted specifications individually, accounting for semantic equivalence.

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

### Evaluation Results


| Metric                   |  Score |
| ------------------------ | -----: |
| Exact Match Accuracy     | 20.00% |
| Specifications Precision | 83.13% |
| Specifications Recall    | 82.14% |
| Specifications F1-score  | 82.63% |
| Product Name Accuracy    | 40.00% |
| Category Accuracy        | 50.00% |
| Price Accuracy           | 86.67% |

**Key Observations:**

- The model achieved an **82.63% F1-score** for specification extraction.
- Price extraction achieved the highest field accuracy at **86.67%**.
- Product name identification remains more challenging, with a field accuracy of **40%**.
- Exact Match Accuracy was **20%**, reflecting the requirement that all evaluated fields must be correct simultaneously.

### Evaluation Metrics

- **Exact Match Accuracy:** Percentage of samples where all evaluated fields match the ground truth.
- **Field Accuracy:** Accuracy calculated independently for each extracted field.
- **Precision:** Proportion of correctly extracted specifications among all predicted specifications.
- **Recall:** Proportion of actual specifications successfully extracted.
- **F1-score:** Harmonic mean of Precision and Recall.

The LLM judge performs semantic comparisons, while Python independently calculates TP, FP, FN, Precision, Recall, F1-score, and the other evaluation metrics.

The final evaluation report is saved as `outputs/evaluation_report.json`.

## 🧪 Automated Testing

The project includes automated tests written with **Pytest** to verify the main components and API behavior.

A total of **34 tests passed successfully**.

| Test Module       |  Tests |
| ----------------- | -----: |
| Preprocessing     |      7 |
| Product Models    |      9 |
| JSON Export       |      6 |
| Gemini Generation |      6 |
| FastAPI Endpoints |      6 |
| **Total**         | **34** |

The tests cover text preprocessing, data validation, JSON serialization, Gemini response handling, and API endpoints.

External Gemini API calls are mocked during testing, so the tests do not require real API requests or API credentials.

Run the complete test suite with:

```bash
python -m pytest -v
```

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

## 👩‍💻 Author

**Rosa Raad**

[GitHub](https://github.com/rosaraad) · [LinkedIn](https://www.linkedin.com/in/rosa-raad/) · [Kaggle](https://www.kaggle.com/rosaraad)
