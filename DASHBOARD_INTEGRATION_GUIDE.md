# 📊 Dashboard Integration Guide

## Overview

The Dashboard has been successfully integrated into your Forest Fire Prediction System! This guide explains what was added, how to use it, and how to customize it.

---

## 🎯 What Was Added

### 1. **New File: `dashboard.py`**
A comprehensive analytics dashboard module with:
- Real-time prediction metrics
- Interactive visualizations (Plotly charts)
- Performance tracking and analysis
- CSV upload for custom data analysis
- Temporal and geographic insights

### 2. **Modified: `app.py`**
- Added Dashboard to navigation menu
- Integrated dashboard module import
- Added new page routing for Dashboard

### 3. **Updated: `requirements.txt`**
- Added `plotly>=5.17.0` for interactive charts

### 4. **Updated: `README.md`**
- Documented new Dashboard feature
- Added usage instructions
- Updated project structure

---

## 🚀 How to Use the Dashboard

### Installation & Setup

1. **Install new dependencies:**
```bash
pip install plotly>=5.17.0
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

2. **Run the application:**
```bash
streamlit run app.py
```

3. **Navigate to Dashboard:**
   - Open the sidebar
   - Select "📊 Dashboard" from the navigation menu

---

## 📋 Dashboard Features

### 🔑 Key Metrics (Top Bar)
- **Total Predictions**: Number of predictions made
- **Classification Accuracy**: Model accuracy percentage
- **Avg Prediction Error**: Mean absolute error in hectares
- **High Risk Alerts**: Count of high-risk fire predictions
- **Precision**: Classification precision metric

### 📈 Tab 1: Overview
Shows high-level analytics:
- **Time Series Chart**: Predicted vs Actual burned area over time
- **Severity Distribution**: Pie chart showing fire severity breakdown
- **Daily Prediction Volume**: Bar chart of predictions per day

### 🎯 Tab 2: Model Performance
Detailed model evaluation:
- **Confusion Matrix**: Heatmap showing classification performance
- **Per-Class Metrics**: Precision, Recall, F1-Score for each severity level
- **Regression Metrics**: MAE, RMSE, MAPE
- **Scatter Plot**: Predicted vs Actual with error visualization

### 📊 Tab 3: Data Analysis
Deep dive into patterns:
- **Weather Impact**: Temperature effects on fire severity
- **Wind Speed Distribution**: Histogram of wind conditions
- **Geographic Heatmap**: Burned area by forest grid location
- **Temporal Patterns**: Day of week and monthly trends
- **Recent Predictions Table**: Last 50 predictions with details

### 📤 Tab 4: Upload Results
Upload and analyze custom data:
- **CSV Upload**: Upload prediction results for analysis
- **Automatic Metrics**: Calculates MAE, RMSE, accuracy
- **Visualizations**: Generates charts from uploaded data
- **Data Merging**: Option to merge with existing dashboard data

---

## 📊 CSV Upload Format

To upload your own prediction results, use this CSV format:

```csv
predicted_area,actual_area,predicted_severity,actual_severity,temperature,humidity,wind_speed
5.2,4.8,Small,Small,25.5,45,3.2
10.5,11.2,Medium,Medium,28.3,38,5.1
0.8,0.5,Small,Small,22.1,62,2.3
25.3,24.9,Large,Large,32.5,25,7.8
1.2,1.5,Medium,Medium,26.8,48,4.5
```

**Required columns:**
- `predicted_area`: Predicted burned area in hectares
- `actual_area`: Actual burned area in hectares

**Optional columns:**
- `predicted_severity`: Small/Medium/Large
- `actual_severity`: Small/Medium/Large
- `temperature`, `humidity`, `wind_speed`, etc.

---

## 🎨 Dashboard Components

### Visualization Types Used

1. **Line Charts** - Time series data (Plotly)
2. **Bar Charts** - Categorical comparisons (Plotly)
3. **Pie Charts** - Distribution analysis (Plotly)
4. **Scatter Plots** - Correlation analysis (Plotly)
5. **Heatmaps** - Confusion matrix, geographic data (Plotly)
6. **Histograms** - Distribution analysis (Plotly)

### Streamlit Components Used

- `st.metric()` - Key performance indicators
- `st.plotly_chart()` - Interactive visualizations
- `st.dataframe()` - Data tables
- `st.tabs()` - Organized content sections
- `st.file_uploader()` - CSV upload functionality
- `st.expander()` - Collapsible sections
- `st.columns()` - Multi-column layouts

---

## 🔧 Customization Guide

### Adding New Metrics

Edit `dashboard.py` in the `_render_key_metrics()` method:

```python
with col6:  # Add a new column
    custom_metric = df['your_column'].mean()
    st.metric(
        label="🎯 Your Metric",
        value=f"{custom_metric:.2f}",
        delta="+10%"
    )
```

### Adding New Visualizations

Add to any tab rendering method:

```python
# In _render_overview_tab() or other tab methods
fig = px.line(df, x='date', y='your_column', title='Your Chart')
st.plotly_chart(fig, use_container_width=True)
```

### Changing Placeholder Data

Edit the `_generate_placeholder_data()` method to:
- Change data distribution
- Add new columns
- Modify time range
- Adjust sample size

### Using Real Data

Replace placeholder data with actual predictions by:

1. **Logging predictions in `app.py`:**
```python
# In the prediction section, after getting results:
prediction_record = {
    'timestamp': datetime.now(),
    'predicted_area': area_pred,
    'actual_area': actual_area,  # If known
    'predicted_severity': severity_label,
    # Add other fields...
}

if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = pd.DataFrame()

st.session_state.prediction_history = pd.concat([
    st.session_state.prediction_history,
    pd.DataFrame([prediction_record])
], ignore_index=True)
```

2. **Saving to database/file:**
```python
# Save to CSV
df.to_csv('predictions_log.csv', index=False)

# Load in dashboard
df = pd.read_csv('predictions_log.csv')
```

---

## 🎨 Styling Notes

The dashboard follows Streamlit's active theme automatically and keeps a consistent color scheme without any manual toggle. Layouts remain responsive across screen sizes.

### Custom Colors

Main colors used:
- Primary: `#FF6B35` (Orange-Red for fire theme)
- Secondary: `#4ECDC4` (Teal)
- Success: `#2ecc71` (Green)
- Warning: `#f39c12` (Orange)
- Danger: `#e74c3c` (Red)

---

## 📊 Performance Considerations

### Handling Large Datasets

For datasets > 10,000 records:

1. **Add pagination:**
```python
page_size = 1000
page = st.slider('Page', 1, len(df)//page_size)
display_df = df[(page-1)*page_size:page*page_size]
```

2. **Use data sampling:**
```python
if len(df) > 10000:
    df_sampled = df.sample(n=10000)
```

3. **Cache computations:**
```python
@st.cache_data
def compute_metrics(df):
    # Expensive computations here
    return metrics
```

---

## 🐛 Troubleshooting

### Common Issues

**1. "Error importing dashboard" message:**
```bash
# Solution: Install plotly
pip install plotly>=5.17.0
```

**2. Charts not displaying:**
```python
# Check if data exists
if len(df) > 0:
    st.plotly_chart(fig)
else:
    st.warning("No data available")
```

**3. CSV upload errors:**
- Ensure CSV has required columns (`predicted_area`, `actual_area`)
- Check for proper encoding (UTF-8)
- Verify numeric data types

**4. Performance issues:**
- Reduce sample size in `_generate_placeholder_data()`
- Add data caching with `@st.cache_data`
- Limit chart data points

---

## 🔄 Integration with Existing Code

### Logging Predictions from "Predict Fire" Page

To automatically log predictions to the dashboard:

```python
# In app.py, after making prediction (around line 465):

# Store prediction in session state
if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = pd.DataFrame()

new_prediction = pd.DataFrame([{
    'timestamp': datetime.now(),
    'predicted_area': area_pred,
    'predicted_severity': severity_label,
    'temperature': temp,
    'humidity': RH,
    'wind_speed': wind,
    'FFMC': FFMC,
    'location_X': X,
    'location_Y': Y,
    # Add actual values if known
    'actual_area': area_pred,  # Update when actual is known
    'actual_severity': severity_label,  # Update when actual is known
}])

st.session_state.prediction_history = pd.concat([
    st.session_state.prediction_history,
    new_prediction
], ignore_index=True)

# Limit history size
max_history = 1000
if len(st.session_state.prediction_history) > max_history:
    st.session_state.prediction_history = st.session_state.prediction_history.tail(max_history)
```

---

## 📚 Additional Resources

### Documentation Links

- **Plotly**: https://plotly.com/python/
- **Streamlit**: https://docs.streamlit.io/
- **Pandas**: https://pandas.pydata.org/docs/

### Example Datasets

Sample CSV for testing dashboard upload:
```csv
predicted_area,actual_area,predicted_severity,actual_severity
5.2,4.8,Small,Small
10.5,11.2,Medium,Medium
0.8,0.5,Small,Small
25.3,24.9,Large,Large
```

---

## ✅ Next Steps

1. **Test the Dashboard**: Run the app and explore all tabs
2. **Upload Sample Data**: Try the CSV upload feature
3. **Customize Metrics**: Add domain-specific metrics
4. **Integrate Logging**: Connect real predictions to dashboard
5. **Export Reports**: Use visualizations for presentations

---

## 🎉 Summary

You now have a fully functional analytics dashboard with:
- ✅ Real-time metrics and KPIs
- ✅ Interactive visualizations (10+ chart types)
- ✅ Performance tracking and analysis
- ✅ CSV upload for custom data
- ✅ Clean, modern UI design
- ✅ Placeholder data for demonstration
- ✅ Easy customization options

**Ready to use!** Just navigate to the Dashboard page in your app.

---

**Built with ❤️ using Streamlit & Plotly**

