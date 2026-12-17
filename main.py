import os
import dotenv
import json
import requests
import typer
from typing_extensions import Annotated

dotenv.load_dotenv()

app = typer.Typer()

API_KEY = os.getenv("CURRENCYLAYER_API_KEY")

url = "https://api.currencylayer.com/live"
params = {
    "access_key": API_KEY,
    "source": "USD",
    "currencies": "USD, EUR, GBP, JPY, CHF, CAD, AUD, NZD, CNY, HKD, SGD, KRW, INR, BDT, PKR, LKR, NPR, AED, SAR, QAR, KWD, BHD, OMR, JOD, TRY, ILS, IQD, LBP, THB, MYR, IDR, PHP, VND, RUB, UAH, PLN, CZK, HUF, RON, BGN, SEK, NOK, DKK, ISK, MXN, BRL, ARS, CLP, COP, ZAR, MAD, TND, DZD, LYD, ETB, UGX, TZS, ZMW, BWP, NAD, MZN, AOA, RWF, MWK, MUR, MVR, BTN, AFN, IRR, UZS, KZT, AZN, GEL, AMD, KGS, BND, KHR, LAK, MMK, MNT, MOP, TWD, BSD, BBD, JMD, TTD, DOP, CRC, GTQ, HNL, PEN, UYU, PYG, BOB, CUP, HTG, FJD, PGK, XAF, XOF"
}

def fetch_currency(url, params=None):
    try:
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {type(e).__name__}")
        return None


IS_FILE_EXIST = True

if IS_FILE_EXIST:
    try:
        with open("response.json", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise SystemExit(f"problem: {e}")
    except FileNotFoundError:
        raise SystemExit("file doesn't exist")
    
else:
    
    if not API_KEY:
        raise SystemExit("The API key is not set")

    data = fetch_currency(url, params=params)

    if not data:
        raise SystemExit("Can't fetch data")

    with open("response.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        


@app.command()
def currency_convert_from_USD(
        cur_name: Annotated[
            str,
            typer.Argument(
                help = "give the currency's abbreviate form which you want to convert from USD"
            )
        ],
        amount: Annotated[
            float,
            typer.Argument(
                help = "enter the amount how much USD do you want to convert in your currency"
            )
        ] = 1
):
    currency = cur_name.upper().strip()
    key = f"USD{currency}"

    if key not in data["quotes"]:
        print("this currency is not available")
        raise typer.Exit(code=1)
    
    currency_quote = data["quotes"][key]
    print(f"{amount} USD = {currency_quote*amount:.2f} {currency}")



if __name__ == "__main__":
    app()

    




