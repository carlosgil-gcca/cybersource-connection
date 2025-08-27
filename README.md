# Cybersource Integration Challenge
This project implements the integration with the Cybersource REST API as part of the technical assessment process.
The solution demonstrates how to perform the main payment flows using Python.

## 📦 Requirements
- Python 3.9 o above
- dotenv pip install requests python-dotenv
- **Cybersource Sandbox** credentials (`merchant_id`, `key_id`, `secret_key`)

## ⚙️ Enviroment variables
Replace the required values in the .env file at the project root with your account details:
- MERCHANT_ID: your merchant ID in Cybersource.
- KEY_ID: the identifier of the HMAC key.
- SECRET_KEY_B64: the secret key in Base64, exactly as provided by Cybersource.
- CYBS_BASE_URL: the base URL of Cybersource (for example: https://apitest.cybersource.com).

## 📂 About Files
### httptools.py
Functions to: authorize and perform REST calls for the flows. This file includes the necessary logic to create a valid Cybersource request.
Main function: call(method, path, body).

### cybersource.py
High level Wrappers of payments API:
- simple_authorization(total, currency, card, bill, is_capture, reject=False)
- capture(total, currency, payment_id)
- reversal(total, reason, payment_id)
- refund(totalAmount, currency, payment_id)

### app.py
Business logic to read a JSON with payment data and execute scenarios:
A jsons folder is included with sample objects to consume the flows.
- auth_and_capture(path) simple_authorization.json
- sale(path) simple_authorization.json
- reversal(path) simple_authorization_and_reversal.json
- refund(path) simple_authorization.json
- reject(path) simple_authorization_reject.json

## ▶️ Ejecución
## Import app
import app

# 1. An authorization transaction and a capture transaction in two separate calls.
main.auth_and_capture("./json/simple_authorization.json")

# 2. An authorization transaction and a capture transaction in a single call.
main.sale("./json/simple_authorization.json")

# 3. An authorization reversal
main.reversal("./json/simple_authorization_and_reversal.json")

# 4. A payment credit (refund).
main.refund("./json/simple_authorization.json")

# 5. Triggering a Decision Manager rejection rule that rejects transactions using the email address reject@cybersource.com 
main.reject("simple_authorization_reject.json")