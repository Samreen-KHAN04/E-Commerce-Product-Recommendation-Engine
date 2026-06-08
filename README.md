# 🛒 E-Commerce Product Recommendation Engine

A Data Structures & Algorithms (DSA) based recommendation system built using the **RetailRocket E-Commerce Dataset**. The project analyzes user interactions such as product views, cart additions, and purchases to generate personalized product recommendations using efficient data structures like Hash Maps, Sets, and Heaps.

---

## 📌 Project Overview

The E-Commerce Product Recommendation Engine is designed to simulate how modern online shopping platforms recommend products to users based on their browsing and purchasing behavior.

The system processes thousands of user-product interactions and identifies products that are most relevant to a particular user. Recommendations are generated using category preferences, interaction weights, and popularity-based fallback mechanisms.

This project demonstrates practical applications of Data Structures and Algorithms in recommendation systems while maintaining efficient performance for large datasets.

---

## 🎯 Objectives

* Analyze user behavior from e-commerce interaction data.
* Build personalized product recommendations.
* Implement DSA concepts in a real-world application.
* Evaluate recommendation quality using Recall@K.
* Generate recommendation reports for users.

---

## 🛠️ Technologies Used

* Python 3
* Pandas
* RetailRocket Dataset
* Data Structures:

  * Hash Maps (Dictionary)
  * Sets
  * Lists
  * Heaps (Priority Queue)

---

## 📂 Project Structure

```text
E-Commerce-Product-Recommendation-Engine/
│
├── data/
│   ├── events.csv
│   └── item_properties_part1.csv
│
├── docs/
│
├── images/
│
├── outputs/
│   └── recommendation_report.txt
│
├── src/
│   ├── product.py
│   ├── user.py
│   ├── recommender.py
│   └── report_generator.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset Information

### RetailRocket Dataset

The RetailRocket dataset contains real-world anonymized e-commerce interactions.

### Events Dataset

Contains:

* Visitor ID
* Item ID
* Event Type

  * View
  * Add To Cart
  * Transaction

### Item Properties Dataset

Contains:

* Product Metadata
* Category Information
* Product Attributes

Dataset Source:

[RetailRocket Dataset](https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset?utm_source=chatgpt.com)

---

## ⚙️ System Architecture

```text
RetailRocket Dataset
        │
        ▼
 Data Loading Module
        │
        ▼
 Product & User Modeling
        │
        ▼
 Interaction Processing
        │
        ▼
 Recommendation Engine
        │
        ▼
 Top-N Product Ranking
        │
        ▼
 Recommendation Report
```

---

## 🧠 DSA Concepts Implemented

### 1. Hash Maps (Dictionary)

Used for:

```python
products[item_id]
users[visitor_id]
product_categories[item_id]
```

Benefits:

* O(1) average lookup time
* Fast retrieval of users and products

---

### 2. Sets

Used for:

```python
interacted_products
preferred_categories
```

Benefits:

* Prevent duplicate entries
* Fast membership checking

---

### 3. Lists

Used for:

```python
views
cart
purchases
```

Benefits:

* Store user interaction history
* Sequential access

---

### 4. Heap (Priority Queue)

Used for:

```python
heapq.nlargest()
```

Benefits:

* Efficient Top-N recommendation retrieval
* O(n log k) complexity

---

## 🚀 Features

### User Behavior Analysis

Tracks:

* Product Views
* Cart Additions
* Purchases

---

### Personalized Recommendations

Uses:

* Category Preferences
* Interaction-Based Scoring
* Popularity Fallback Strategy

---

### Similar Product Discovery

Find products belonging to the same category.

---

### Top Categories Analysis

Displays categories with the highest number of products.

---

### Recall@10 Evaluation

Measures recommendation effectiveness.

Formula:

Recall@K=\frac{Relevant\ Recommended\ Items}{Total\ Relevant\ Items}

---

### Report Generation

Exports recommendations into a text report.

---

## 🔥 Recommendation Strategy

### Interaction Weights

| Interaction    | Score |
| -------------- | ----- |
| Purchase       | +70   |
| Add To Cart    | +30   |
| View           | +10   |
| Category Match | +50   |

### Workflow

```text
User Interactions
       │
       ▼
Identify Categories
       │
       ▼
Score Candidate Products
       │
       ▼
Apply Interaction Weights
       │
       ▼
Heap Ranking
       │
       ▼
Top-N Recommendations
```

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/E-Commerce-Product-Recommendation-Engine.git

cd E-Commerce-Product-Recommendation-Engine
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

---

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash
python main.py
```

---

## 📋 Menu Options

```text
1. View Dataset Summary
2. Show Active Users
3. Generate Recommendations
4. Similar Products
5. Top Categories
6. Recall@10
7. Export Report
8. Exit
```

---

## 📈 Sample Output

```text
Most Active Users

Visitor ID: 163561 | Interactions: 423
Visitor ID: 286616 | Interactions: 415
Visitor ID: 1093035 | Interactions: 312
```

### Recommendation Example

```text
Recommendations

Item: 188068 | Score: 130
Item: 389220 | Score: 90
Item: 451365 | Score: 90
Item: 76933  | Score: 90
Item: 227368 | Score: 90
```

---

## 📊 Time Complexity Analysis

| Operation              | Complexity |
| ---------------------- | ---------- |
| User Lookup            | O(1)       |
| Product Lookup         | O(1)       |
| Category Lookup        | O(1)       |
| Recommendation Scoring | O(n)       |
| Top-N Heap Ranking     | O(n log k) |
| Similar Product Search | O(n)       |

---

## 🎓 Learning Outcomes

Through this project, the following concepts were implemented and understood:

* Data Structures in Real Applications
* Recommendation System Design
* User Behavior Analytics
* Priority Queue Optimization
* Performance Evaluation Metrics
* E-Commerce Data Processing

---

## 🔮 Future Enhancements

* Content-Based Filtering
* Collaborative Filtering
* Machine Learning Recommendations
* FAISS Similarity Search
* LightGBM Ranking Model
* LambdaMART Ranking
* ANN-Based Recommendation Retrieval
* NDCG Evaluation Metric
* Web-Based Dashboard
* FastAPI Integration

---

## 👨‍💻 Author

**Samreen Begum**

B.Tech Information Technology

Passionate about Data Structures, Machine Learning, Data Science, and Software Development.

---

## ⭐ If you found this project useful

Give the repository a star and share your feedback! ⭐
#
