# Files API test
## Description:
1. These tests are for free market data which possible to take with API .
Using API is 'https://api.marketstack.com/v2'
Tests were created for endpoint https://api.marketstack.com/v2/eod   The endpoint has only GET method (the same like all other endpoints for the server)
2. Were created next tests:
- Get data for one symbol ("AAPL" and "MSFT" just for tests)
- Get data for several symbols
- Schema validation for data for several symbols
- Verification that access is prohibited without valid access key
These tests are cover main functionality and main security case.
Important note: current valid access key has limited number of using for a month (near 30 times only)

## To run test:
1. Checkout the repository 
2. Recommended but not necessary step: Open terminal, navigate to core folder of the project and create virtual environment for the project and activate it (for example **python -m venv venv** and then **venv\Scripts\activate.bat** (for Windows))
2. In project's core folder run **pip install -r requirements.txt**
3. After requirements is installed run in the same folder **python -m pytest**

## GIF of successful run
[enter link description here](TestAPIRun.gif)