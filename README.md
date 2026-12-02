# AI-Based NSE Stock Market Screener

An interactive Python-based stock screening and analysis application built using Streamlit, technical indicators and machine learning.

## Overview

The application screens NSE-listed equities and presents stock analysis through an interactive dashboard. It combines technical indicator analysis, machine learning probability estimates and market-data integration.

## Features

- NSE equity stock selection and screening
- SMMA 20 and SMMA 120 crossover analysis
- BUY and SELL signal identification
- Random Forest-based classification and probability estimates
- ACCEPT, AVOID and WAIT decision categories
- LIVE mode with Angel One SmartAPI and WebSocket integration
- REPLAY mode for historical/simulated analysis
- Interactive Streamlit dashboard
- Price and bid/ask quantity filters

**Note:** Replay-mode bid/ask values are simulated or derived values, not actual exchange order-book data. Live functionality requires valid Angel One SmartAPI credentials and an active market-data connection.

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Random Forest
- Angel One SmartAPI
- WebSocket

## Project Structure

- `app.py` – Streamlit dashboard
- `analysis_engine.py` – Technical analysis and machine learning
- `angel_api.py` – Angel One API integration
- `angel_market_data.py` – Angel One market data
- `live_engine.py` – Live scanning functionality
- `market_data.py` – Market data handling
- `real_market_engine.py` – Real-market data engine

## Installation

1. Clone this repository.
2. Install the required Python dependencies:

   `pip install -r requirements.txt`

3. Configure your Angel One credentials using a local `.env` file based on `.env.example`.
4. Start the application:

   `streamlit run app.py`

## Running the Application

Select the preferred data mode in the dashboard:

- **LIVE** – Uses the Angel One integration and requires valid credentials and market connectivity.
- **REPLAY** – Runs replay analysis using the available historical/simulated data.
## Disclaimer

This project is intended for educational and research purposes. Its outputs are not investment advice or automated trade-execution instructions.
