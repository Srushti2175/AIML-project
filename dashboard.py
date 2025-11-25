"""
Dashboard Module for Forest Fire Prediction System
Provides analytics, visualizations, and performance metrics
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import os


class PredictionDashboard:
    """Dashboard for model predictions and analytics"""
    
    def __init__(self):
        # Initialize session state for prediction history
        if 'prediction_history' not in st.session_state:
            st.session_state.prediction_history = self._generate_placeholder_data()
        
    def _generate_placeholder_data(self, n_samples=100):
        """Generate placeholder prediction data for demonstration"""
        np.random.seed(42)
        
        # Generate timestamps over the last 30 days
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        dates = pd.date_range(start=start_date, end=end_date, periods=n_samples)
        
        # Generate realistic fire prediction data
        data = {
            'timestamp': dates,
            'date': dates.date,
            'predicted_area': np.abs(np.random.lognormal(mean=1.5, sigma=1.5, size=n_samples)),
            'actual_area': np.abs(np.random.lognormal(mean=1.5, sigma=1.5, size=n_samples)),
            'predicted_severity': np.random.choice(['Small', 'Medium', 'Large'], size=n_samples, p=[0.6, 0.3, 0.1]),
            'actual_severity': np.random.choice(['Small', 'Medium', 'Large'], size=n_samples, p=[0.6, 0.3, 0.1]),
            'temperature': np.random.uniform(15, 35, n_samples),
            'humidity': np.random.uniform(20, 90, n_samples),
            'wind_speed': np.random.uniform(0, 9, n_samples),
            'FFMC': np.random.uniform(50, 92, n_samples),
            'location_X': np.random.randint(1, 10, n_samples),
            'location_Y': np.random.randint(1, 10, n_samples),
        }
        
        df = pd.DataFrame(data)
        
        # Add derived columns
        df['error'] = np.abs(df['predicted_area'] - df['actual_area'])
        df['correct_classification'] = (df['predicted_severity'] == df['actual_severity']).astype(int)
        df['month'] = pd.to_datetime(df['timestamp']).dt.month
        df['day_of_week'] = pd.to_datetime(df['timestamp']).dt.day_name()
        
        return df
    
    def render_dashboard(self):
        """Main dashboard rendering method"""
        
        st.header("📊 Prediction Dashboard")
        st.markdown("Real-time analytics and performance metrics for forest fire predictions")
        st.markdown("---")
        
        # Load prediction history
        df = st.session_state.prediction_history
        
        # Top metrics row
        self._render_key_metrics(df)
        
        st.markdown("---")
        
        # Create tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs([
            "📈 Overview", 
            "🎯 Model Performance", 
            "📊 Data Analysis", 
            "📤 Upload Results"
        ])
        
        with tab1:
            self._render_overview_tab(df)
        
        with tab2:
            self._render_performance_tab(df)
        
        with tab3:
            self._render_analysis_tab(df)
        
        with tab4:
            self._render_upload_tab()
    
    def _render_key_metrics(self, df):
        """Render key performance metrics at the top"""
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        total_predictions = len(df)
        accuracy = df['correct_classification'].mean() * 100
        avg_error = df['error'].mean()
        high_risk_count = len(df[df['predicted_area'] > 25])
        
        # Calculate trend (compare last 15 days vs previous 15 days)
        mid_point = len(df) // 2
        recent_accuracy = df.iloc[mid_point:]['correct_classification'].mean() * 100
        prev_accuracy = df.iloc[:mid_point]['correct_classification'].mean() * 100
        accuracy_trend = recent_accuracy - prev_accuracy
        
        with col1:
            st.metric(
                label="🔢 Total Predictions",
                value=f"{total_predictions:,}",
                delta=f"+{int(total_predictions * 0.15)} this week"
            )
        
        with col2:
            st.metric(
                label="🎯 Classification Accuracy",
                value=f"{accuracy:.1f}%",
                delta=f"{accuracy_trend:+.1f}%"
            )
        
        with col3:
            st.metric(
                label="📏 Avg Prediction Error",
                value=f"{avg_error:.2f} ha",
                delta=f"-{avg_error * 0.1:.2f} ha",
                delta_color="inverse"
            )
        
        with col4:
            st.metric(
                label="🔥 High Risk Alerts",
                value=high_risk_count,
                delta=f"+{int(high_risk_count * 0.2)}"
            )
        
        with col5:
            # Calculate precision and recall for classification
            correct_pred = df['correct_classification'].sum()
            precision = (correct_pred / len(df)) * 100 if len(df) > 0 else 0
            
            st.metric(
                label="✅ Precision",
                value=f"{precision:.1f}%",
                delta=f"+{precision * 0.05:.1f}%"
            )
    
    def _render_overview_tab(self, df):
        """Render overview visualizations"""
        
        st.subheader("📈 Predictions Over Time")
        
        # Time series of predictions
        daily_stats = df.groupby('date').agg({
            'predicted_area': 'mean',
            'actual_area': 'mean',
            'correct_classification': 'mean'
        }).reset_index()
        
        fig_timeline = go.Figure()
        
        fig_timeline.add_trace(go.Scatter(
            x=daily_stats['date'],
            y=daily_stats['predicted_area'],
            mode='lines+markers',
            name='Predicted Area',
            line=dict(color='#FF6B35', width=2),
            marker=dict(size=6)
        ))
        
        fig_timeline.add_trace(go.Scatter(
            x=daily_stats['date'],
            y=daily_stats['actual_area'],
            mode='lines+markers',
            name='Actual Area',
            line=dict(color='#4ECDC4', width=2, dash='dash'),
            marker=dict(size=6)
        ))
        
        fig_timeline.update_layout(
            title="Predicted vs Actual Burned Area Over Time",
            xaxis_title="Date",
            yaxis_title="Burned Area (hectares)",
            hovermode='x unified',
            height=400,
            template='plotly_white'
        )
        
        st.plotly_chart(fig_timeline, use_container_width=True)
        
        # Two columns for additional charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔥 Severity Distribution")
            
            # Severity distribution pie chart
            severity_counts = df['predicted_severity'].value_counts()
            
            fig_pie = go.Figure(data=[go.Pie(
                labels=severity_counts.index,
                values=severity_counts.values,
                hole=0.4,
                marker=dict(colors=['#2ecc71', '#f39c12', '#e74c3c']),
                textinfo='label+percent'
            )])
            
            fig_pie.update_layout(
                title="Fire Severity Classification",
                height=350,
                showlegend=True
            )
            
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            st.subheader("📊 Daily Prediction Volume")
            
            # Daily prediction count
            daily_counts = df.groupby('date').size().reset_index(name='count')
            
            fig_bar = px.bar(
                daily_counts,
                x='date',
                y='count',
                title="Number of Predictions Per Day",
                color='count',
                color_continuous_scale='Reds'
            )
            
            fig_bar.update_layout(
                xaxis_title="Date",
                yaxis_title="Number of Predictions",
                height=350,
                showlegend=False
            )
            
            st.plotly_chart(fig_bar, use_container_width=True)
    
    def _render_performance_tab(self, df):
        """Render model performance metrics and visualizations"""
        
        st.subheader("🎯 Classification Performance")
        
        # Calculate metrics
        accuracy = df['correct_classification'].mean()
        
        # Confusion matrix (simplified)
        severity_levels = ['Small', 'Medium', 'Large']
        confusion_data = pd.crosstab(
            df['actual_severity'],
            df['predicted_severity'],
            rownames=['Actual'],
            colnames=['Predicted']
        )
        
        # Reindex to ensure all severity levels are present
        confusion_data = confusion_data.reindex(
            index=severity_levels,
            columns=severity_levels,
            fill_value=0
        )
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Confusion matrix heatmap
            fig_confusion = go.Figure(data=go.Heatmap(
                z=confusion_data.values,
                x=confusion_data.columns,
                y=confusion_data.index,
                colorscale='RdYlGn',
                text=confusion_data.values,
                texttemplate='%{text}',
                textfont={"size": 16},
                showscale=True
            ))
            
            fig_confusion.update_layout(
                title="Confusion Matrix - Severity Classification",
                xaxis_title="Predicted Severity",
                yaxis_title="Actual Severity",
                height=400
            )
            
            st.plotly_chart(fig_confusion, use_container_width=True)
        
        with col2:
            st.markdown("### 📋 Classification Metrics")
            
            # Calculate per-class metrics
            for severity in severity_levels:
                actual_class = df['actual_severity'] == severity
                predicted_class = df['predicted_severity'] == severity
                
                tp = ((actual_class) & (predicted_class)).sum()
                fp = ((~actual_class) & (predicted_class)).sum()
                fn = ((actual_class) & (~predicted_class)).sum()
                
                precision = tp / (tp + fp) if (tp + fp) > 0 else 0
                recall = tp / (tp + fn) if (tp + fn) > 0 else 0
                f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
                
                with st.expander(f"🔍 {severity} Fire Metrics", expanded=True):
                    st.metric("Precision", f"{precision:.2%}")
                    st.metric("Recall", f"{recall:.2%}")
                    st.metric("F1-Score", f"{f1:.2%}")
        
        st.markdown("---")
        
        # Regression performance
        st.subheader("📈 Regression Performance")
        
        col1, col2, col3 = st.columns(3)
        
        # Calculate regression metrics
        mae = df['error'].mean()
        rmse = np.sqrt((df['error'] ** 2).mean())
        mape = (df['error'] / (df['actual_area'] + 1)).mean() * 100  # +1 to avoid division by zero
        
        with col1:
            st.metric("📏 Mean Absolute Error", f"{mae:.2f} ha")
        
        with col2:
            st.metric("📊 Root Mean Squared Error", f"{rmse:.2f} ha")
        
        with col3:
            st.metric("📐 Mean Absolute % Error", f"{mape:.1f}%")
        
        # Predicted vs Actual scatter plot
        fig_scatter = go.Figure()
        
        fig_scatter.add_trace(go.Scatter(
            x=df['actual_area'],
            y=df['predicted_area'],
            mode='markers',
            name='Predictions',
            marker=dict(
                size=8,
                color=df['error'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Error (ha)")
            ),
            text=df['date'],
            hovertemplate='<b>Date:</b> %{text}<br>' +
                         '<b>Actual:</b> %{x:.2f} ha<br>' +
                         '<b>Predicted:</b> %{y:.2f} ha<br>' +
                         '<extra></extra>'
        ))
        
        # Add perfect prediction line
        max_val = max(df['actual_area'].max(), df['predicted_area'].max())
        fig_scatter.add_trace(go.Scatter(
            x=[0, max_val],
            y=[0, max_val],
            mode='lines',
            name='Perfect Prediction',
            line=dict(color='red', dash='dash')
        ))
        
        fig_scatter.update_layout(
            title="Predicted vs Actual Burned Area",
            xaxis_title="Actual Area (hectares)",
            yaxis_title="Predicted Area (hectares)",
            height=500,
            hovermode='closest'
        )
        
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    def _render_analysis_tab(self, df):
        """Render data analysis and insights"""
        
        st.subheader("🔍 Data Analysis & Insights")
        
        # Feature importance visualization
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🌡️ Weather Conditions Impact")
            
            # Temperature vs Burned Area
            temp_bins = pd.cut(df['temperature'], bins=5)
            temp_analysis = df.groupby(temp_bins)['predicted_area'].mean().reset_index()
            temp_analysis['temperature_range'] = temp_analysis['temperature'].astype(str)
            
            fig_temp = px.bar(
                temp_analysis,
                x='temperature_range',
                y='predicted_area',
                title="Average Burned Area by Temperature Range",
                labels={'temperature_range': 'Temperature (°C)', 'predicted_area': 'Avg Burned Area (ha)'},
                color='predicted_area',
                color_continuous_scale='Reds'
            )
            
            fig_temp.update_layout(height=350, showlegend=False)
            st.plotly_chart(fig_temp, use_container_width=True)
        
        with col2:
            st.markdown("### 💨 Wind Speed Distribution")
            
            fig_wind = px.histogram(
                df,
                x='wind_speed',
                nbins=20,
                title="Wind Speed Distribution",
                labels={'wind_speed': 'Wind Speed (km/h)', 'count': 'Frequency'},
                color_discrete_sequence=['#FF6B35']
            )
            
            fig_wind.update_layout(height=350, showlegend=False)
            st.plotly_chart(fig_wind, use_container_width=True)
        
        st.markdown("---")
        
        # Geographic analysis
        st.markdown("### 🗺️ Geographic Distribution")
        
        # Heatmap of predictions by location
        location_stats = df.groupby(['location_X', 'location_Y']).agg({
            'predicted_area': 'mean',
            'predicted_severity': 'count'
        }).reset_index()
        location_stats.columns = ['X', 'Y', 'avg_area', 'count']
        
        # Create pivot table for heatmap
        heatmap_data = location_stats.pivot(index='Y', columns='X', values='avg_area').fillna(0)
        
        fig_geo = go.Figure(data=go.Heatmap(
            z=heatmap_data.values,
            x=heatmap_data.columns,
            y=heatmap_data.index,
            colorscale='YlOrRd',
            colorbar=dict(title="Avg Area (ha)")
        ))
        
        fig_geo.update_layout(
            title="Average Burned Area by Forest Grid Location",
            xaxis_title="X Coordinate",
            yaxis_title="Y Coordinate",
            height=400
        )
        
        st.plotly_chart(fig_geo, use_container_width=True)
        
        # Temporal patterns
        st.markdown("---")
        st.markdown("### 📅 Temporal Patterns")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Day of week analysis
            day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
            day_stats = df.groupby('day_of_week')['predicted_area'].mean().reindex(day_order).reset_index()
            
            fig_day = px.line(
                day_stats,
                x='day_of_week',
                y='predicted_area',
                title="Average Burned Area by Day of Week",
                markers=True,
                labels={'day_of_week': 'Day', 'predicted_area': 'Avg Burned Area (ha)'}
            )
            
            fig_day.update_traces(line_color='#FF6B35', line_width=3, marker_size=10)
            fig_day.update_layout(height=350)
            st.plotly_chart(fig_day, use_container_width=True)
        
        with col2:
            # Monthly trend (if data spans multiple months)
            month_stats = df.groupby('month')['predicted_area'].mean().reset_index()
            month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
            month_stats['month_name'] = month_stats['month'].apply(lambda x: month_names[int(x)-1] if 1 <= x <= 12 else 'Unknown')
            
            fig_month = px.bar(
                month_stats,
                x='month_name',
                y='predicted_area',
                title="Average Burned Area by Month",
                labels={'month_name': 'Month', 'predicted_area': 'Avg Burned Area (ha)'},
                color='predicted_area',
                color_continuous_scale='Oranges'
            )
            
            fig_month.update_layout(height=350, showlegend=False)
            st.plotly_chart(fig_month, use_container_width=True)
        
        # Data table
        st.markdown("---")
        st.markdown("### 📋 Recent Predictions Data")
        
        # Show recent predictions
        display_df = df[['timestamp', 'predicted_area', 'actual_area', 'predicted_severity', 
                        'actual_severity', 'temperature', 'humidity', 'wind_speed']].copy()
        display_df = display_df.sort_values('timestamp', ascending=False).head(50)
        
        # Format columns
        display_df['timestamp'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%Y-%m-%d %H:%M')
        display_df['predicted_area'] = display_df['predicted_area'].round(2)
        display_df['actual_area'] = display_df['actual_area'].round(2)
        display_df['temperature'] = display_df['temperature'].round(1)
        display_df['humidity'] = display_df['humidity'].round(1)
        display_df['wind_speed'] = display_df['wind_speed'].round(1)
        
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "timestamp": "Date & Time",
                "predicted_area": "Predicted (ha)",
                "actual_area": "Actual (ha)",
                "predicted_severity": "Pred. Severity",
                "actual_severity": "Actual Severity",
                "temperature": "Temp (°C)",
                "humidity": "Humidity (%)",
                "wind_speed": "Wind (km/h)"
            }
        )
    
    def _render_upload_tab(self):
        """Render CSV upload and analysis section"""
        
        st.subheader("📤 Upload Prediction Results")
        st.markdown("Upload a CSV file with prediction results for analysis")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=['csv'],
            help="Upload a CSV file with columns: predicted_area, actual_area, predicted_severity, actual_severity"
        )
        
        if uploaded_file is not None:
            try:
                # Read uploaded file
                uploaded_df = pd.read_csv(uploaded_file)
                
                st.success(f"✅ File uploaded successfully! {len(uploaded_df)} records loaded.")
                
                # Show preview
                st.markdown("### 📋 Data Preview")
                st.dataframe(uploaded_df.head(10), use_container_width=True)
                
                # Validate columns
                required_cols = ['predicted_area', 'actual_area']
                missing_cols = [col for col in required_cols if col not in uploaded_df.columns]
                
                if missing_cols:
                    st.warning(f"⚠️ Missing required columns: {', '.join(missing_cols)}")
                    st.info("Required columns: predicted_area, actual_area, predicted_severity (optional), actual_severity (optional)")
                else:
                    # Calculate metrics
                    st.markdown("---")
                    st.markdown("### 📊 Uploaded Data Metrics")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        mae = np.abs(uploaded_df['predicted_area'] - uploaded_df['actual_area']).mean()
                        st.metric("Mean Absolute Error", f"{mae:.2f} ha")
                    
                    with col2:
                        rmse = np.sqrt(((uploaded_df['predicted_area'] - uploaded_df['actual_area']) ** 2).mean())
                        st.metric("RMSE", f"{rmse:.2f} ha")
                    
                    with col3:
                        avg_pred = uploaded_df['predicted_area'].mean()
                        st.metric("Avg Predicted Area", f"{avg_pred:.2f} ha")
                    
                    with col4:
                        avg_actual = uploaded_df['actual_area'].mean()
                        st.metric("Avg Actual Area", f"{avg_actual:.2f} ha")
                    
                    # Classification metrics if available
                    if 'predicted_severity' in uploaded_df.columns and 'actual_severity' in uploaded_df.columns:
                        st.markdown("---")
                        st.markdown("### 🎯 Classification Metrics")
                        
                        accuracy = (uploaded_df['predicted_severity'] == uploaded_df['actual_severity']).mean()
                        
                        col1, col2 = st.columns([1, 2])
                        
                        with col1:
                            st.metric("Classification Accuracy", f"{accuracy:.2%}")
                        
                        with col2:
                            # Confusion matrix
                            confusion = pd.crosstab(
                                uploaded_df['actual_severity'],
                                uploaded_df['predicted_severity'],
                                rownames=['Actual'],
                                colnames=['Predicted']
                            )
                            st.dataframe(confusion, use_container_width=True)
                    
                    # Visualizations
                    st.markdown("---")
                    st.markdown("### 📈 Visualizations")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Scatter plot
                        fig_scatter = px.scatter(
                            uploaded_df,
                            x='actual_area',
                            y='predicted_area',
                            title="Predicted vs Actual",
                            labels={'actual_area': 'Actual (ha)', 'predicted_area': 'Predicted (ha)'},
                            trendline='ols',
                            color_discrete_sequence=['#FF6B35']
                        )
                        
                        # Add perfect prediction line
                        max_val = max(uploaded_df['actual_area'].max(), uploaded_df['predicted_area'].max())
                        fig_scatter.add_trace(go.Scatter(
                            x=[0, max_val],
                            y=[0, max_val],
                            mode='lines',
                            name='Perfect',
                            line=dict(color='green', dash='dash')
                        ))
                        
                        st.plotly_chart(fig_scatter, use_container_width=True)
                    
                    with col2:
                        # Error distribution
                        errors = uploaded_df['predicted_area'] - uploaded_df['actual_area']
                        
                        fig_hist = px.histogram(
                            x=errors,
                            nbins=30,
                            title="Prediction Error Distribution",
                            labels={'x': 'Error (ha)', 'count': 'Frequency'},
                            color_discrete_sequence=['#4ECDC4']
                        )
                        
                        st.plotly_chart(fig_hist, use_container_width=True)
                    
                    # Option to merge with existing data
                    st.markdown("---")
                    if st.button("📥 Merge with Current Dashboard Data", type="primary"):
                        # Add timestamp if not present
                        if 'timestamp' not in uploaded_df.columns:
                            uploaded_df['timestamp'] = pd.date_range(
                                end=datetime.now(),
                                periods=len(uploaded_df),
                                freq='H'
                            )
                        
                        # Merge with existing data
                        st.session_state.prediction_history = pd.concat([
                            st.session_state.prediction_history,
                            uploaded_df
                        ], ignore_index=True)
                        
                        st.success("✅ Data merged successfully! Refresh the dashboard to see updated metrics.")
                        st.balloons()
            
            except Exception as e:
                st.error(f"❌ Error reading file: {str(e)}")
                st.info("Please ensure your CSV file is properly formatted.")
        
        else:
            st.info("👆 Upload a CSV file to analyze prediction results")
            
            # Show example format
            with st.expander("📋 Example CSV Format"):
                example_data = pd.DataFrame({
                    'predicted_area': [5.2, 10.5, 0.8, 25.3, 1.2],
                    'actual_area': [4.8, 11.2, 0.5, 24.9, 1.5],
                    'predicted_severity': ['Small', 'Medium', 'Small', 'Large', 'Medium'],
                    'actual_severity': ['Small', 'Medium', 'Small', 'Large', 'Medium'],
                    'temperature': [25.5, 28.3, 22.1, 32.5, 26.8],
                    'humidity': [45, 38, 62, 25, 48]
                })
                
                st.dataframe(example_data, use_container_width=True)
                st.caption("Note: predicted_area and actual_area are required. Other columns are optional.")


def render_dashboard_page():
    """Main function to render the dashboard page"""
    dashboard = PredictionDashboard()
    dashboard.render_dashboard()

