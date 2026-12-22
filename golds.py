import requests
gold_url = "https://api.gold-api.com/price/XAU" 
gold_response = requests.get(gold_url)
gold_data = gold_response.json()
gold_price = gold_data['price'] 
gram_24 = gold_price / 31.1035  # Convert price per ounce to price per gram
gram_21= gram_24 * 0.875  # Convert price per gram to price per 21 grams (0.875 ounces)
rates_url = "https://open.er-api.com/v6/latest/USD"
rates_response = requests.get(rates_url)
rates_data = rates_response.json()
egp_rate = rates_data['rates']['EGP']  # Get the exchange rate for USD to EGP
sar_rate = rates_data['rates']['SAR']  # Get the exchange rate for USD to SAR
gram_24egp = gram_24 * egp_rate  # Convert price per gram to EGP
gram_24sar = gram_24 * sar_rate  # Convert price per gram to SAR
gram_21egp = gram_21 * egp_rate  # Convert price per 21 grams to EGP
gram_21sar = gram_21 * sar_rate  # Convert price per 21 grams to SAR
print ("------------gold price per gram in EGP and SAR------------ ")
print("Price of 24 carat gold per gram in EGP: ", round(gram_24egp, 2))
print("Price of 24 carat gold per gram in SAR: ", round(gram_24sar, 2))
print("Price of 21 carat gold per gram in EGP: ", round(gram_21egp, 2))
print("Price of 21 carat gold per gram in SAR: ", round(gram_21sar, 2))

