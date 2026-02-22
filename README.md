
# AgriSmart: Farmer Decision Support System

## Overview
AgriSmart is an AI-driven decision support platform designed to assist farmers across the entire agricultural lifecycle — from crop planning and soil management to post-harvest quality assessment and market integration. The system combines machine learning, real-time weather data, and agricultural domain knowledge to reduce losses, optimize inputs, and improve farm productivity.

---

## Key Objectives

- Reduce post-harvest losses through predictive analytics  
- Optimize crop planning and resource utilization  
- Improve soil health management practices  
- Enable market access and price intelligence  
- Provide actionable, data-driven decision support  

---

## Core Features

### 1. Crop Recommendation System
- Predicts optimal crops based on:
  - NPK soil levels
  - pH
  - Temperature & humidity
  - Rainfall
- Supports 22 crop types including rice, maize, wheat, cotton, etc.
- Uses supervised machine learning models.

---

### 2. Fertilizer Recommendation Engine
- Analyzes:
  - Soil type
  - Crop type
  - Moisture
  - Temperature & humidity
  - NPK values
- Recommends suitable fertilizers (Urea, DAP, 14-35-14, 28-28).
- Provides crop-specific nutrient optimization.

---

### 3. Water Usage Prediction
- Predicts weekly irrigation requirements.
- Inputs include:
  - Soil moisture
  - Temperature
  - Humidity
  - Solar radiation
  - Wind speed
- Supports major crops such as wheat, rice, and corn.

---

### 4. Crop Yield Prediction
- Forecasts expected production using:
  - Historical yield data
  - Rainfall patterns
  - Pesticide usage
  - Average temperature
  - Cultivated area
- Enables long-term planning.

---

### 5. Crop Rotation Planning
- Recommends optimal crop sequences.
- Considers:
  - Previous crop
  - Soil nutrients
  - Texture and moisture
  - Temperature
- Helps maintain soil fertility and reduce pest risks.

---

### 6. Weather Forecasting & Monitoring
- Real-time weather integration via API.
- Provides:
  - Temperature
  - Humidity
  - Wind speed
  - Pressure
  - Cloud conditions
- Includes SMS/WhatsApp alerts.
- Displays sunrise and sunset information.

---

### 7. Market Intelligence Platform
- Buy/sell marketplace for agricultural produce.
- Price prediction based on crop quality.
- Demand trend analysis.

---

### 8. Government Scheme Integration
- Centralized database of agricultural schemes.
- Direct links to application portals.
- Includes support programs, insurance schemes, and subsidy initiatives.

---

### 9. Food Quality Assessment
- Predicts produce quality using:
  - Freshness indicators
  - Color intensity
  - Moisture
  - Sugar content
  - pH levels
- Assists in determining market value.

---

### 10. Educational Resources
- Guides for measuring soil parameters.
- Instructions in English and Hindi.
- Equipment recommendation links.

---

## Technology Stack

### Frontend
- HTML
- CSS
- Bootstrap
- JavaScript

### Backend
- Python (Flask Framework)

### Machine Learning
- Scikit-learn
- Joblib / Pickle

### Data Sources & Integration
- Weather API integration
- Agricultural datasets

### Communication
- SMS & WhatsApp notification services

---

## System Impact

### Post-Harvest Loss Reduction
- Quality prediction for harvest timing
- Market price insights
- Weather-based logistics planning

### Crop Planning Optimization
- Yield forecasting
- Fertilizer efficiency
- Intelligent crop rotation

### Market Integration
- Direct farmer-buyer connections
- Price intelligence tools
- Financial risk mitigation via schemes

### Soil Health Management
- Balanced nutrient recommendations
- Long-term soil sustainability guidance

---

## Strengths

- End-to-end agricultural decision support  
- Real-time data integration  
- Multi-language accessibility  
- Government ecosystem connectivity  
- Comprehensive AI-based recommendations  

---

## Future Enhancements

- Post-harvest spoilage risk prediction models  
- Advanced market demand forecasting  
- Integrated risk-aware dashboards  
- Storage and logistics optimization guidance  

---

## Installation

```bash
git clone <repository-url>
cd agrismart
pip install -r requirements.txt
python Agriculturesite/Agriculturesite/app.py
