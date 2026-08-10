# 🔍 TrustLens – AI Product Authenticity & Review Verifier

TrustLens is an AI-powered web application designed to help users evaluate the **authenticity and reliability of online product reviews**.

The application accepts an e-commerce product URL, collects product and review information, analyzes individual reviews using AI-based sentiment and fake-review detection, calculates trust scores, and presents the results through a React-based dashboard.

> **Project Status:** Under development / deployment in progress

---

## 📌 Problem Statement

Online shopping platforms contain a large number of customer reviews. However, some reviews may be:

* Fake or artificially generated
* Repetitive or suspicious
* Overly positive or negative
* Misleading to potential buyers

Because customers often depend heavily on ratings and reviews before purchasing a product, it is difficult to determine whether the displayed review information is genuinely trustworthy.

**TrustLens** aims to provide an additional layer of analysis by examining product reviews and generating understandable trust-related insights.

---

## 💡 Proposed Solution

TrustLens provides a workflow in which a user:

1. Enters an online product URL.
2. The backend identifies the supported platform.
3. Product information and reviews are collected.
4. Each review is analyzed.
5. Sentiment is determined.
6. A fake-review/trust analysis is performed.
7. A trust score is calculated.
8. A summary of the reviews is generated.
9. Product and review information is stored in MySQL.
10. The results are displayed in the React frontend.

---

## ✨ Key Features

### 🛒 Product Analysis

Users can submit a product URL for analysis.

The backend receives the URL through the `/analyze` API and passes it to the appropriate scraper.

### 🌐 E-Commerce Scraping

The project contains a scraper architecture with:

* Amazon scraper
* Flipkart scraper
* Base scraper
* Scraper Factory

The `ScraperFactory` selects the appropriate scraper according to the supplied URL.

### 🤖 Fake Review Analysis

TrustLens analyzes review text using a transformer-based sentiment pipeline.

The current fake-review service uses:

`distilbert-base-uncased-finetuned-sst-2-english`

The service produces:

* Sentiment label
* Confidence score
* Trust score

The current implementation maps model confidence to a trust score using predefined thresholds.

### 😊 Sentiment Analysis

Reviews are processed by the analysis service and assigned sentiment information.

The analysis pipeline records:

* Sentiment label
* Confidence
* Trust score

The project contains a dedicated `sentiment_service.py`.

### ⭐ Trust Score

TrustLens calculates a product-level trust score using the project's trust-score service.

The analysis service combines review-level analysis with the product-level trust calculation.

### 📝 Review Summary

The project contains a dedicated summary service that generates a summary from the analyzed reviews. The `/analyze` workflow calls this service after review analysis.

### 💾 MySQL Database

TrustLens stores analyzed product and review information in MySQL.

The backend contains repositories for:

* Products
* Reviews

The project currently uses:

```text
products
reviews
```

as the main database tables.

### 📊 Dashboard

The React frontend provides a dashboard-oriented interface for displaying product and review analysis results.

The frontend is built with React and Vite and contains components, pages, services, styles, and assets.

---

# 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │       User          │
                    │ Product URL Input   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   React Frontend    │
                    │       Vite          │
                    └──────────┬──────────┘
                               │
                               │ HTTP Request
                               ▼
                    ┌─────────────────────┐
                    │   Flask Backend     │
                    │      app.py         │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  /analyze Endpoint  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │  Scraper Factory   │
                    └──────────┬──────────┘
                               │
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
        ┌────────────────┐          ┌────────────────┐
        │ Amazon Scraper │          │Flipkart Scraper│
        └────────┬───────┘          └────────┬───────┘
                 │                           │
                 └─────────────┬─────────────┘
                               ▼
                    ┌─────────────────────┐
                    │ Product + Reviews   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   AI Analysis       │
                    ├─────────────────────┤
                    │ Sentiment Analysis  │
                    │ Fake Review Analysis│
                    │ Confidence          │
                    │ Trust Score         │
                    │ Review Summary      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │    MySQL Database   │
                    ├─────────────────────┤
                    │ Products            │
                    │ Reviews             │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ React Dashboard     │
                    │ Analysis Results    │
                    └─────────────────────┘
```

---

# 🧰 Technology Stack

## Frontend

| Technology      | Purpose                         |
| --------------- | ------------------------------- |
| React           | User interface                  |
| Vite            | Frontend development/build tool |
| Axios           | API communication               |
| Chart.js        | Charts and visualization        |
| Recharts        | Data visualization              |
| React Icons     | UI icons                        |
| React Hot Toast | Notifications                   |
| React Spinners  | Loading indicators              |
| Tailwind CSS    | Styling                         |
| html2canvas     | Screenshot/export support       |
| jsPDF           | PDF generation                  |

These dependencies are present in the current `frontend/package.json`.

---

## Backend

| Technology      | Purpose                        |
| --------------- | ------------------------------ |
| Python          | Backend programming language   |
| Flask           | REST API                       |
| Flask-CORS      | Frontend/backend communication |
| Transformers    | AI-based text analysis         |
| MySQL Connector | Database connectivity          |
| BeautifulSoup   | HTML parsing                   |
| Playwright      | Browser-based scraping         |
| Requests        | HTTP communication             |

The Flask application registers the analysis blueprint and exposes the main application endpoint.

---

## Database

```text
MySQL
   │
   ├── products
   │
   └── reviews
```

The backend contains:

```text
database/
├── connection.py
├── product_repository.py
└── review_repository.py
```

These repository modules handle database-related operations.

---

# 📂 Project Structure

```text
TrustLens/
│
├── backend/
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── product_repository.py
│   │   └── review_repository.py
│   │
│   ├── routes/
│   │   └── analyze.py
│   │
│   ├── scraper/
│   │   ├── __init__.py
│   │   ├── amazon_scraper.py
│   │   ├── base_scraper.py
│   │   ├── flipkart_scraper.py
│   │   └── scraper_factory.py
│   │
│   ├── services/
│   │   ├── analysis_service.py
│   │   ├── fake_review_service.py
│   │   ├── sentiment_service.py
│   │   ├── summary_service.py
│   │   └── trust_score_service.py
│   │
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── test.py
│   ├── test_db.py
│   ├── test_fake_review.py
│   └── test_sentiment.py
│
├── frontend/
│   │
│   ├── public/
│   │
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── styles/
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── package-lock.json
│   ├── index.html
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

The current GitHub repository structure confirms the separate backend and frontend applications and the backend modules shown above.

---

# 🔄 Application Workflow

The main backend workflow is implemented in:

```text
backend/routes/analyze.py
```

The process is:

### 1. Receive Product URL

The frontend sends the product URL to:

```http
POST /analyze
```

The endpoint reads the URL from the JSON request body.

Example:

```json
{
  "url": "PRODUCT_URL"
}
```

---

### 2. Select Scraper

The backend uses:

```text
ScraperFactory
```

to select the appropriate scraper for the supplied URL.

---

### 3. Scrape Product

The selected scraper extracts product information and reviews.

The result is stored in a structure containing product information and:

```text
reviews
```

---

### 4. Analyze Reviews

Each review is passed through the fake-review service.

The current service produces:

```text
sentiment
confidence
trust_score
```

The transformer model used by the current implementation is:

```text
distilbert-base-uncased-finetuned-sst-2-english
```

---

### 5. Sentiment Analysis

The analysis service processes the review text and attaches sentiment and confidence information.

---

### 6. Calculate Product Trust Score

The product-level trust score is calculated through:

```text
TrustScoreService
```

and attached to the product analysis result.

---

### 7. Generate Summary

The analyzed reviews are passed to:

```text
SummaryService
```

to produce a review summary.

---

### 8. Save Product

The final product analysis is stored through:

```text
ProductRepository
```

---

### 9. Save Reviews

The analyzed reviews are stored through:

```text
ReviewRepository
```

---

### 10. Return Result

Finally, the backend returns the complete analysis as JSON to the React frontend.

---

# 🔌 API

## Health Check

### `GET /`

Returns the current backend status.

Example response:

```json
{
  "project": "TrustLens",
  "status": "Running"
}
```

This route is implemented in `backend/app.py`.

---

## Analyze Product

### `GET /analyze`

Used as an API availability check.

Example response:

```json
{
  "message": "API is working. Use POST to analyze a product."
}
```

---

### `POST /analyze`

Analyzes a product using its URL.

Request:

```json
{
  "url": "PRODUCT_URL"
}
```

The endpoint performs scraping, review analysis, sentiment analysis, trust calculation, summary generation, and database storage.

---

# 🗄️ Database Design

## Products Table

The project stores product-level information such as:

```text
id
product_name
brand
price
rating
total_ratings
review_count
image
platform
product_url
created_at
trust_score
```

---

## Reviews Table

The review-level information includes:

```text
id
product_id
reviewer
review_title
review_text
rating
review_date
sentiment
confidence
trust_score
```

The `product_id` connects reviews with the corresponding product.

---

# 🧠 AI Analysis

TrustLens currently uses a transformer-based sentiment pipeline for review analysis.

The model configured in the current fake-review service is:

```text
distilbert-base-uncased-finetuned-sst-2-english
```

The model returns a sentiment label and confidence score. TrustLens then converts the confidence into a review trust score according to the current application's threshold logic.

### Current trust mapping

```text
Confidence > 0.98  → Trust Score 95
Confidence > 0.95  → Trust Score 85
Confidence > 0.90  → Trust Score 75
Otherwise           → Trust Score 60
```

This represents the **current implementation**, not a general scientific definition of fake-review probability.

---

# 🧪 Testing

The backend currently contains test files for:

```text
test.py
test_db.py
test_fake_review.py
test_sentiment.py
```

These are intended to help test backend functionality including database connectivity, fake-review analysis, and sentiment analysis.

---

# 🚀 Running the Project Locally

## 1. Clone the Repository

```bash
git clone https://github.com/PokaleKrushna05/TrustLens.git
cd TrustLens
```

---

## 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create a Python virtual environment:

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

> The repository currently contains `backend/requirements.txt`; keep this file updated with the dependencies required by your local environment before deployment.

---

## 3. Configure MySQL

Create a MySQL database named:

```text
trustlens
```

Make sure MySQL is running.

Update the database connection configuration used by your backend.

Example structure:

```python
mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="YOUR_PASSWORD",
    database="trustlens"
)
```

**Do not commit real database passwords or production credentials to GitHub.**

---

## 4. Start Flask Backend

From the `backend` directory:

```bash
python app.py
```

The backend should run locally on the configured Flask port.

The root endpoint can then be checked using:

```text
http://localhost:5000/
```

---

## 5. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

The frontend package currently uses Vite and provides the `dev`, `build`, `lint`, and `preview` scripts.

---

# 🌐 Frontend–Backend Communication

During local development, the React application communicates with the Flask API.

The Flask application currently allows the Vite development origin:

```text
http://localhost:5173
```

through Flask-CORS.

For production deployment, the allowed frontend origin should be configured for the deployed frontend URL.

---

# ☁️ Deployment

The project is structured as two applications:

```text
Frontend → React + Vite
Backend  → Python + Flask
Database → MySQL
```

The recommended deployment architecture is:

```text
                 ┌──────────────────────┐
                 │   React Frontend     │
                 │   Vite Application   │
                 └──────────┬───────────┘
                            │
                            │ HTTPS API
                            ▼
                 ┌──────────────────────┐
                 │    Flask Backend     │
                 │      Railway         │
                 └──────────┬───────────┘
                            │
                            │ MySQL
                            ▼
                 ┌──────────────────────┐
                 │    MySQL Database    │
                 │      Railway         │
                 └──────────────────────┘
```

> **Deployment status:** Deployment configuration is currently being prepared.

---

# 🔐 Security Notes

Never commit:

```text
.env
database passwords
API keys
private credentials
production secrets
```

Use environment variables for production credentials.

For example:

```text
DB_HOST
DB_PORT
DB_USER
DB_PASSWORD
DB_NAME
```

Production credentials should be stored in the deployment platform's environment-variable settings rather than directly inside source code.

---

# 📈 Future Improvements

Possible future improvements include:

* More advanced fake-review detection
* Reviewer behavior analysis
* Duplicate-review detection
* Review similarity analysis
* More e-commerce platforms
* Better trust-score methodology
* User authentication
* Product comparison
* Historical product tracking
* Advanced analytics dashboard
* Improved deployment configuration
* Automated testing and CI/CD
* Production-grade logging and monitoring

---

# 🎯 Project Objectives

The main objectives of TrustLens are:

1. Help users make better online purchasing decisions.
2. Analyze product reviews automatically.
3. Detect potentially suspicious or unreliable reviews.
4. Provide understandable review sentiment information.
5. Calculate product and review trust scores.
6. Store analysis results for future reference.
7. Provide a user-friendly visualization dashboard.

---

# 👨‍💻 Technologies Used

```text
Frontend
├── React
├── Vite
├── Axios
├── Tailwind CSS
├── Chart.js
└── Recharts

Backend
├── Python
├── Flask
├── Flask-CORS
├── Transformers
├── Playwright
└── BeautifulSoup

Database
└── MySQL

Development Tools
├── Git
├── GitHub
├── VS Code
└── Postman
```

---

# 📚 Project Structure Summary

| Layer         | Technology                 | Responsibility                                       |
| ------------- | -------------------------- | ---------------------------------------------------- |
| Frontend      | React + Vite               | User interface and dashboard                         |
| API           | Flask                      | Handles application requests                         |
| Scraping      | Playwright / BeautifulSoup | Collects product/review information                  |
| AI            | Transformers               | Review text analysis                                 |
| Services      | Python                     | Sentiment, fake-review, summary and trust processing |
| Database      | MySQL                      | Stores products and reviews                          |
| Communication | Axios / HTTP               | Frontend ↔ Backend communication                     |

---

# 👥 Project

**Project Name:** TrustLens

**Category:** AI / Machine Learning / Full-Stack Web Application

**Purpose:** Product authenticity and review verification

**Repository:**
https://github.com/PokaleKrushna05/TrustLens

---

# 📄 License

This project is developed for educational and project-development purposes.

---

## ⭐ TrustLens

**Analyze reviews. Understand sentiment. Estimate trust. Make better decisions.**
