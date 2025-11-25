# 🚀 Dashboard Quick Start Guide

## Installation (One-Time Setup)

```bash
# Install the new required package
pip install plotly>=5.17.0

# Or install all dependencies
pip install -r requirements.txt
```

---

## Running the Dashboard

```bash
# Start the Streamlit app
streamlit run app.py
```

Then:
1. Open your browser (usually auto-opens at `http://localhost:8501`)
2. Click **"📊 Dashboard"** in the sidebar navigation
3. Explore the 4 tabs: Overview, Model Performance, Data Analysis, Upload Results

---

## Dashboard Features at a Glance

| Tab | What You'll See |
|-----|-----------------|
| 📈 **Overview** | Time series charts, severity distribution, daily volumes |
| 🎯 **Model Performance** | Confusion matrix, accuracy metrics, regression analysis |
| 📊 **Data Analysis** | Weather patterns, geographic heatmaps, temporal trends |
| 📤 **Upload Results** | Upload your own CSV files for custom analysis |

---

## Quick Actions

### View Key Metrics
✅ At the top of the dashboard, see 5 key metrics:
- Total Predictions
- Classification Accuracy
- Average Error
- High Risk Alerts
- Precision

### Analyze Performance
✅ Go to **Model Performance** tab to see:
- Confusion matrix
- Per-class precision, recall, F1-scores
- Regression scatter plot

### Upload Your Data
✅ Go to **Upload Results** tab:
1. Click "Choose a CSV file"
2. Upload a file with columns: `predicted_area`, `actual_area`
3. View automatic analysis and visualizations
4. Optionally merge with dashboard data

---

## Sample CSV Format

```csv
predicted_area,actual_area,predicted_severity,actual_severity
5.2,4.8,Small,Small
10.5,11.2,Medium,Medium
0.8,0.5,Small,Small
25.3,24.9,Large,Large
```

---

## Placeholder Data

The dashboard comes with **100 sample predictions** over the last 30 days for demonstration. This lets you:
- See how visualizations look
- Test all features immediately
- Understand the expected data format

You can replace this with real data later!

---

## Common Tasks

### Export a Chart
1. Hover over any Plotly chart
2. Click the camera icon in the top-right
3. Chart downloads as PNG

### Filter Data
Currently shows all data. To add filtering:
- Use the date picker in Streamlit
- Filter by severity level
- Select specific locations

### Customize Metrics
Edit `dashboard.py` to add your own metrics and charts. See `DASHBOARD_INTEGRATION_GUIDE.md` for details.

---

## Troubleshooting

**Dashboard not loading?**
```bash
pip install plotly>=5.17.0
```

**No data showing?**
- Dashboard uses placeholder data by default
- Upload your own CSV in the "Upload Results" tab

**Charts look empty?**
- Check that placeholder data is generating correctly
- Try refreshing the page

---

## What's Next?

1. ✅ **Test all tabs** - Explore each section
2. ✅ **Upload sample data** - Try the CSV upload feature
3. ✅ **Customize** - Add your own metrics (see integration guide)
4. ✅ **Integrate** - Connect real predictions from your model
5. ✅ **Share** - Export visualizations for reports

---

## File Structure

```
your-project/
├── app.py                          # Main app (modified)
├── dashboard.py                    # Dashboard module (NEW)
├── ml_pipeline.py                  # ML logic
├── requirements.txt                # Updated with plotly
├── DASHBOARD_INTEGRATION_GUIDE.md  # Full documentation (NEW)
└── DASHBOARD_QUICKSTART.md         # This file (NEW)
```

---

## Key Features Summary

✅ **5 Key Metrics** displayed at the top  
✅ **10+ Interactive Charts** (time series, pie, bar, scatter, heatmaps)  
✅ **4 Organized Tabs** for different analyses  
✅ **CSV Upload** for custom data analysis  
✅ **Placeholder Data** pre-loaded for demo  
✅ **Responsive Design** adapts to screen size  
✅ **Theme Support** works with light/dark modes  
✅ **Production Ready** clean, well-documented code  

---

**Ready to explore!** 🎉

Run `streamlit run app.py` and select "📊 Dashboard" from the sidebar.

---

**Questions?** Check the full integration guide: `DASHBOARD_INTEGRATION_GUIDE.md`

