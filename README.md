# COVID-19 Data Visualization Dashboard

A Python-based data visualization project that analyzes global COVID-19 statistics using **Pandas**, **Matplotlib**, and **Seaborn**. The project generates insightful charts and graphs to explore confirmed cases, deaths, testing statistics, and country-wise comparisons.

## 📌 Features

- Global cumulative cases vs deaths visualization
- Global daily new COVID-19 cases
- Global daily new COVID-19 deaths
- India daily new cases trend
- Top 10 countries by confirmed cases
- Top 10 countries by deaths
- Top 10 countries by cases per million
- Scatter plot: Cases vs Deaths per Million
- Scatter plot: Cases vs Tests per Million
- Correlation heatmap of COVID-19 numerical features

---

## 📂 Project Structure

```
covid-19-data-visualisation-dashboard/
│
├── main.py
├── worldometer_coronavirus_daily_data.csv
│
├── global_cumulative_cases_deaths.png
├── global_daily_new_cases.png
├── global_daily_new_deaths.png
├── india_daily_new_cases.png
├── top10_confirmed_cases.png
├── top10_deaths.png
├── top10_cases_per_million.png
├── scatter_cases_vs_deaths_per_million.png
├── scatter_cases_vs_tests_per_million.png
├── covid_correlation_heatmap.png
│
└── README.md
```

---

## 📊 Dataset

The project uses a COVID-19 dataset containing worldwide daily coronavirus statistics, including:

- Country
- Date
- Total Cases
- New Cases
- Total Deaths
- New Deaths
- Total Tests
- Cases per Million
- Deaths per Million
- Tests per Million
- Population

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/covid-19-data-visualisation-dashboard.git

cd covid-19-data-visualisation-dashboard
```

Install the required libraries:

```bash
pip install pandas matplotlib seaborn numpy
```

---

## ▶️ Running the Project

Execute the main script:

```bash
python main.py
```

The script will:

1. Load the COVID-19 dataset.
2. Clean and preprocess the data.
3. Generate multiple visualizations.
4. Save all charts as PNG images in the project directory.

---

## 📈 Generated Visualizations

### Global Trends

- Global cumulative cases vs deaths
- Daily new cases
- Daily new deaths

### Country Analysis

- India daily new cases
- Top 10 countries by confirmed cases
- Top 10 countries by deaths
- Top 10 countries by cases per million

### Relationship Analysis

- Cases per Million vs Deaths per Million
- Cases per Million vs Tests per Million

### Correlation Analysis

- Heatmap showing correlations among numerical COVID-19 variables.

---

## 📷 Sample Outputs

The project generates figures similar to:

- Global cumulative cases and deaths
- Daily trend analysis
- Top 10 country comparisons
- Scatter plots
- Correlation heatmap

---

## 📚 Learning Outcomes

This project demonstrates:

- Data cleaning with Pandas
- Exploratory Data Analysis (EDA)
- Statistical visualization
- Correlation analysis
- Time-series visualization
- Comparative data visualization
- Working with real-world datasets

---

## 🔮 Future Improvements

- Interactive dashboard using Plotly or Dash
- Streamlit web application
- Geographic map visualizations
- Vaccination trend analysis
- Automated report generation
- Real-time COVID-19 data integration through APIs

---

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/your-username

---

## 📄 License

This project is licensed under the MIT License.
