# 🛒 E-commerce Funnel, Retention & RFM Analysis

An end-to-end **business analytics and data science project** analyzing e-commerce clickstream and transaction data to understand customer behavior, identify conversion bottlenecks, measure retention, and segment customers using **RFM analysis**.

The project demonstrates a complete analytics workflow:

**Raw Data → SQL Analysis → Python EDA → Funnel Analysis → Cohort Retention → RFM Segmentation → Dashboard → Business Recommendations**

Built using **Python, SQL, Pandas, NumPy, Matplotlib, SQLite, and Power BI-ready data**.

---

## 👨‍💻 About Me

**Yogesh Andhare**

B.Sc. Computer Science Graduate | Data Analyst / Data Science Fresher

I am interested in using **Python, SQL, data visualization, statistics, and machine learning** to solve real-world business problems and turn data into actionable insights.

### 🔗 My Profiles

* **GitHub:** https://github.com/yogesh-codess
* **LinkedIn:** https://www.linkedin.com/in/yogeshandhare12/

---

# 🎯 Project Objective

E-commerce businesses generate large amounts of user and transaction data, but raw data alone does not explain:

* Where customers drop out of the purchase journey
* Which marketing channels convert the best
* Whether customers return after their first purchase
* Which customers generate the most revenue
* Which customer segments are at risk of being lost

This project answers these questions using **SQL + Python + data visualization**.

The analysis focuses on five major areas:

1. Conversion Funnel Analysis
2. Channel & Device Conversion
3. Cohort Retention Analysis
4. RFM Customer Segmentation
5. Interactive Dashboard & Business Recommendations

---

# 🧰 Tech Stack

### Programming & Analysis

* Python
* Pandas
* NumPy
* Matplotlib

### Database & SQL

* SQL
* SQLite
* CTEs
* JOINs
* CASE statements
* Window Functions
* `COUNT(DISTINCT ...)`
* `NTILE()`
* Date Functions

### Visualization

* Matplotlib
* Interactive HTML Dashboard
* Power BI-ready datasets

### Tools

* Jupyter Notebook
* VS Code
* Git
* GitHub

---

# 📁 Project Structure

```text
ecommerce-funnel-retention-analysis/

├── data/
│   ├── users.csv
│   ├── events.csv
│   └── orders.csv
│
├── sql/
│   └── analysis.sql
│
├── src/
│   ├── generate_data.py
│   ├── run_analysis.py
│   ├── build_interactive_dashboard.py
│   └── prepare_powerbi.py
│
├── charts/
│   └── generated analysis charts
│
├── powerbi/
│   ├── Power BI-ready tables
│   ├── DAX
│   └── build guide
│
├── interactive_dashboard.html
├── requirements.txt
└── README.md
```

---

# 📊 Dataset

The project uses a **synthetically generated e-commerce dataset** so that the complete project can be reproduced without downloading external datasets.

The dataset contains three main tables:

| Table    | Description          | Important Columns                                         |
| -------- | -------------------- | --------------------------------------------------------- |
| `users`  | One row per customer | `user_id`, `signup_date`, `acquisition_channel`, `device` |
| `events` | User journey events  | `user_id`, `event_name`, `event_time`                     |
| `orders` | Completed purchases  | `user_id`, `order_time`, `revenue`                        |

The customer journey follows:

```text
Product View
     ↓
Add to Cart
     ↓
Begin Checkout
     ↓
Purchase
```

---

# 🔍 Analysis Performed

## 1. Conversion Funnel Analysis

### Business Question

**Where are customers dropping out of the purchase journey?**

I calculated the number of unique users reaching each stage of the funnel.

### Metrics

**Step Conversion Rate**

```text
Users at Current Stage
─────────────────────── × 100
Users at Previous Stage
```

The analysis identified the **Product View → Add to Cart** transition as a major funnel leak.

### Business Recommendation

Improve product-page performance through:

* Better product information
* Clearer CTAs
* Product reviews
* Pricing/value messaging
* A/B testing

---

# 📱 2. Conversion by Channel & Device

The analysis compares customer conversion across:

### Acquisition Channels

* Email
* Paid Search
* Social
* Other channels

### Devices

* Mobile
* Desktop

This helps identify which acquisition channels and devices generate higher-quality customers.

### Key Finding

Email and Paid Search showed stronger conversion performance than Social.

Desktop users also converted at a significantly higher rate than Mobile users in the synthetic dataset.

### Business Recommendation

Investigate the mobile purchasing experience, especially:

* Checkout usability
* Page loading speed
* Form complexity
* Payment experience
* Mobile CTA placement

---

# 📈 3. Cohort Retention Analysis

### Business Question

**Do customers come back after their first purchase?**

Customers are grouped into cohorts based on the month of their first purchase.

For example:

```text
January 2026 Cohort
February 2026 Cohort
March 2026 Cohort
...
```

Customer activity is then tracked across subsequent months.

### Retention Metric

```text
Customers Active in Month N
──────────────────────────── × 100
Customers in Original Cohort
```

This creates a cohort retention matrix/heatmap.

### Business Use

Retention analysis helps identify:

* Repeat purchase behavior
* Customer churn
* Weak retention periods
* Opportunities for retention campaigns

---

# 👥 4. RFM Customer Segmentation

RFM analysis was used to identify high-value and at-risk customers.

### R — Recency

How recently did the customer purchase?

### F — Frequency

How frequently does the customer purchase?

### M — Monetary

How much money has the customer spent?

Each metric is scored using quintiles with SQL window functions.

```sql
NTILE(5) OVER (ORDER BY ...)
```

Customers are then grouped into segments such as:

```text
🏆 Champions
💎 Loyal Customers
⚠️ At Risk
😴 Lost Customers
```

### Business Strategy

| Segment   | Suggested Action           |
| --------- | -------------------------- |
| Champions | Rewards & loyalty programs |
| Loyal     | Cross-selling & upselling  |
| At Risk   | Win-back campaigns         |
| Lost      | Re-engagement campaigns    |

---

# 📊 5. Interactive Dashboard

The project includes an interactive HTML dashboard.

The dashboard allows users to explore:

* Overall KPIs
* Funnel performance
* Conversion rates
* Device performance
* Channel performance
* RFM segments
* Revenue distribution
* Cohort retention

The dashboard can be opened directly in a browser.

```text
interactive_dashboard.html
```

A **Power BI-ready dataset** is also included for creating a Power BI version of the dashboard.

---

# 💡 Key Business Insights

### 1. Funnel Leakage

The largest drop-off occurs near the beginning of the purchase funnel.

**Recommendation:** Improve product-page engagement and test different product-page experiences.

### 2. Mobile Conversion Gap

Mobile users show lower conversion compared with desktop users.

**Recommendation:** Audit the mobile checkout experience.

### 3. Channel Performance

Email and Paid Search show stronger conversion compared with Social.

**Recommendation:** Prioritize high-performing acquisition channels while investigating why Social traffic converts poorly.

### 4. Revenue Concentration

High-value customer segments contribute a significant portion of total revenue.

**Recommendation:** Prioritize retention and win-back campaigns for valuable customers.

---

# 🧠 SQL Concepts Demonstrated

This project demonstrates practical SQL techniques including:

### Aggregations

```sql
COUNT()
SUM()
AVG()
```

### Unique User Analysis

```sql
COUNT(DISTINCT user_id)
```

### Joins

```sql
LEFT JOIN
INNER JOIN
```

### Conditional Logic

```sql
CASE WHEN
```

### Common Table Expressions

```sql
WITH ...
```

### Window Functions

```sql
NTILE(5) OVER (...)
```

### Date Analysis

```sql
strftime()
```

These techniques are commonly used for customer analytics, product analytics, marketing analytics, and business intelligence.

---

# 🐍 Python Skills Demonstrated

The Python analysis uses:

* Pandas for data manipulation
* NumPy for numerical operations
* Matplotlib for visualization
* SQLite for local analytical queries
* Python scripting for automation

The workflow generates the dataset, executes the analysis, creates visualizations, and prepares dashboard data.

---

# 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/yogesh-codess/ecommerce-funnel-retention-analysis.git
```

```bash
cd ecommerce-funnel-retention-analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

Or:

```bash
pip install pandas numpy matplotlib
```

### 3. Generate the dataset

```bash
python src/generate_data.py
```

### 4. Run the analysis

```bash
python src/run_analysis.py
```

### 5. Build the interactive dashboard

```bash
python src/build_interactive_dashboard.py
```

### 6. Open the dashboard

Open:

```text
interactive_dashboard.html
```

in your browser.

---

# 📌 What I Learned

Through this project, I practiced:

* Translating business questions into analytical problems
* SQL-based customer analysis
* Funnel analysis
* Customer retention analysis
* Cohort analysis
* RFM segmentation
* Data visualization
* Business storytelling
* Turning analytical findings into recommendations
* Building reproducible Python data pipelines

---

# 🎯 Future Improvements

Possible extensions include:

* [ ] Replace synthetic data with a real e-commerce dataset
* [ ] Build a complete Power BI dashboard
* [ ] Add statistical significance testing
* [ ] Add customer churn prediction
* [ ] Build an ML model for purchase prediction
* [ ] Add time-series revenue forecasting
* [ ] Perform A/B test analysis
* [ ] Deploy the dashboard online

---

# 👨‍💻 Author

## Yogesh Andhare

**B.Sc. Computer Science Graduate | Data Analyst / Data Science Fresher**

### Skills

```text
Python | SQL | Pandas | NumPy | Matplotlib
Power BI | Excel | Machine Learning | Data Analysis
```

### Connect With Me

**GitHub:**
https://github.com/yogesh-codess

**LinkedIn:**
https://www.linkedin.com/in/yogeshandhare12/

---

⭐ If you find this project useful, feel free to explore the repository and connect with me on LinkedIn.