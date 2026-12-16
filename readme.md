# COVID-19 Data Analysis

An exploratory data analysis and visualization project examining global and US COVID-19 metrics—including confirmed cases, deaths, recoveries, testing rates, regional trends, and medical conditions—using **Plotly**, **Matplotlib**, and **WordCloud**.

## Project Structure

```text
Covid_Data_Analysis/
├── Data/
│   ├── covid.csv
│   ├── covid_grouped.csv
│   └── coviddeath.csv
├── Images/
│   ├── Table_DS1.png
│   ├── Bar_Chart_TotalCases.png
│   ├── Bar_Chart_TotalTests_Hor.png
│   ├── Bar_Chart_TotalTests_Continent.png
│   ├── Scatter_TotalTests_Continent_Log-Y.png
│   ├── Scatter_TotalCase_Log-Y(2).png
│   ├── Scatter_TotalPerMillion.png
│   ├── Bar_Chart_Confirmed_Log-Y.png
│   ├── Bar_Chart_Confirmed_US.png
│   ├── Bar_Chart_Recovered_US.png
│   ├── Choropleth_Map_Confirmed.png
│   └── WordCloud1.png
├── notebooks/
│   └── notebook.ipynb
├── main.py
├── requirements.txt
└── README.md
```

## Demo Visualizations

#### Total Confirmed Cases — Top 15 Countries ![...](Images/Bar_Chart_TotalCases.png)

#### Total Tests Conducted — Top 15 Countries ![...](Images/Bar_Chart_TotalTests_Hor.png)

#### Total Tests by Continent ![...](Images/Bar_Chart_TotalTests_Continent.png)

#### Total Tests by Continent — Logarithmic Scale ![...](Images/Scatter_TotalTests_Continent_Log-Y.png)

#### Total Cases Across Top 30 Countries — Logarithmic Scale ![...](Images/Scatter_TotalCase_Log-Y(2).png)

#### Tests Per 1 Million Population — Top 30 Countries ![...](Images/Scatter_TotalPerMillion.png)

### 3. Chronological Trends & United States Focus

#### Global Confirmed Cases Over Time — Logarithmic Scale ![...](Images/Bar_Chart_Deaths.png)

#### Confirmed Cases Progression in the US ![...](Images/Bar_Chart_Confirmed_US.png)

#### Recovered Cases Progression in the US ![...](Images/Bar_Chart_Recovered_US.png)

### 4. Geographic & Text Visualizations

#### Global Confirmed Cases Choropleth Map ![...](Images/Choropleth_Map_Confirmed.png)

#### Prominent Health Conditions Word Cloud ![...](Images/WordCloud1.png)

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/Covid_Data_Analysis.git
   cd Covid_Data_Analysis
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the script or notebook**
   - Execute the script directly:
     ```bash
     python main.py
     ```
   - Or open and run `notebooks/notebook.ipynb` in VS Code or Jupyter Notebook.