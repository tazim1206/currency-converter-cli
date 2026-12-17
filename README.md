# Currency Converter CLI
 
Convert USD into other currencies from the terminal using the [currencylayer](https://currencylayer.com) API.
 
## Setup
 
```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install requests python-dotenv typer
```
 
Create a `.env` file with your free currencylayer key (never commit it):
 
```
CURRENCYLAYER_API_KEY=your_key_here
```
 
## Usage
 
```bash
python main.py BDT 100
python main.py eur 10.5
python main.py JPY          # amount defaults to 1
```
 
Output: `100.0 USD = <converted amount> BDT`
 
## Fetching fresh rates
 
By default the tool reads the saved `response.json` and makes no API calls. To download fresh rates, set `IS_FILE_EXIST = False` in `main.py`, run any command once, then set it back to `True`. On the first run (no `response.json` yet), do this first.
 
## Limitations
 
- Converts from USD only (free plan).
- Free plan: 100 requests/month, rates updated daily.
 