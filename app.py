import cybersource, json, sys

#1. An authorization transaction and a capture transaction in two separate calls.
def auth_and_capture(path: str):
    required_keys = ["total", "currency", "card", "bill"]
    required_card_keys = ["number", "expirationMonth", "expirationYear"]
    required_bill_keys = ["firstName", "lastName", "address1", "locality", "administrativeArea", "postalCode",
                           "country", "email", "phoneNumber"]
    with open(path, "r", encoding="utf-8") as f:
        simple_authorization = json.load(f)
    check_params(required_keys, simple_authorization)
    total = simple_authorization["total"]
    currency = simple_authorization["currency"]
    card = simple_authorization["card"]
    bill = simple_authorization["bill"]

    check_params(required_card_keys, card, "card")
    check_params(required_bill_keys, bill, "bill")
    print("------Start Authorization-------\n")
    auth_response = cybersource.simple_authorization(total, currency, card, bill, False)
    print(f"Authorization Response: \n {auth_response}")
    print("------End Authorization-------\n\n")
    response_code = auth_response[0]
    body = auth_response[1]
    payment_id = body["id"]
    if response_code == 201:
        print("------Start Capture-------\n")
        capture_response = cybersource.capture(total, currency, payment_id)
        print(f"Capture Response: \n {capture_response}")
        print("------End Capture-------\n")

#2. An authorization transaction and a capture transaction in a single call.
def sale(path: str):
    required_keys = ["total", "currency", "card", "bill"]
    required_card_keys = ["number", "expirationMonth", "expirationYear"]
    required_bill_keys = ["firstName", "lastName", "address1", "locality", "administrativeArea", "postalCode",
                           "country", "email", "phoneNumber"]
    with open(path, "r", encoding="utf-8") as f:
        simple_authorization = json.load(f)
    check_params(required_keys, simple_authorization)
    total = simple_authorization["total"]
    currency = simple_authorization["currency"]
    card = simple_authorization["card"]
    bill = simple_authorization["bill"]

    check_params(required_card_keys, card, "card")
    check_params(required_bill_keys, bill, "bill")
    print("------Start Sale-------\n")
    sale_response = cybersource.simple_authorization(total, currency, card, bill, True)
    print(f"Sale Response: \n {sale_response}")
    print("------End Sale-------\n\n")

#3. An authorization reversal
def reversal(path):
    required_keys = ["total", "currency", "card", "bill", "reason"]
    required_card_keys = ["number", "expirationMonth", "expirationYear"]
    required_bill_keys = ["firstName", "lastName", "address1", "locality", "administrativeArea", "postalCode",
                           "country", "email", "phoneNumber"]
    with open(path, "r", encoding="utf-8") as f:
        simple_authorization = json.load(f)
    check_params(required_keys, simple_authorization)
    total = simple_authorization["total"]
    currency = simple_authorization["currency"]
    card = simple_authorization["card"]
    bill = simple_authorization["bill"]
    reason = simple_authorization["reason"]

    check_params(required_card_keys, card, "card")
    check_params(required_bill_keys, bill, "bill")
    print("------Start Authorization-------\n")
    auth_response = cybersource.simple_authorization(total, currency, card, bill, False)
    print(f"Authorization Response: \n {auth_response}")
    print("------End Authorization-------\n\n")
    response_code = auth_response[0]
    body = auth_response[1]
    payment_id = body["id"]
    if response_code == 201:
        print("------Start Reversal-------\n")
        reversal_response = cybersource.reversal(total, reason, payment_id)
        print(f"Reversal Response: \n {auth_response}")
        print("------End Reversal-------\n")
    
#4. A payment credit (refund).
def refund(path):
    required_keys = ["total", "currency", "card", "bill"]
    required_card_keys = ["number", "expirationMonth", "expirationYear"]
    required_bill_keys = ["firstName", "lastName", "address1", "locality", "administrativeArea", "postalCode",
                           "country", "email", "phoneNumber"]
    with open(path, "r", encoding="utf-8") as f:
        simple_authorization = json.load(f)
    check_params(required_keys, simple_authorization)
    total = simple_authorization["total"]
    currency = simple_authorization["currency"]
    card = simple_authorization["card"]
    bill = simple_authorization["bill"]

    check_params(required_card_keys, card, "card")
    check_params(required_bill_keys, bill, "bill")
    print("------Start Sale-------\n")
    sale_response = cybersource.simple_authorization(total, currency, card, bill, True)
    print(f"Sale Response: \n {sale_response}")
    print("------End Sale-------\n\n")
    response_code = sale_response[0]
    body = sale_response[1]
    payment_id = body["id"]
    if response_code == 201:
        print("------Start Refund-------\n")
        refund_response = cybersource.refund(total, currency, payment_id)
        print(f"Refund Response: \n {refund_response}")
        print("------End Refund-------\n\n")

#5. Triggering a Decision Manager rejection rule that rejects transactions using the email address reject@cybersource.com 
def reject(path: str):
    required_keys = ["total", "currency", "card", "bill"]
    required_card_keys = ["number", "expirationMonth", "expirationYear"]
    required_bill_keys = ["firstName", "lastName", "address1", "locality", "administrativeArea", "postalCode",
                           "country", "email", "phoneNumber"]
    with open(path, "r", encoding="utf-8") as f:
        simple_authorization = json.load(f)
    check_params(required_keys, simple_authorization)
    total = simple_authorization["total"]
    currency = simple_authorization["currency"]
    card = simple_authorization["card"]
    bill = simple_authorization["bill"]

    check_params(required_card_keys, card, "card")
    check_params(required_bill_keys, bill, "bill")
    print("------Start Authorization-------\n")
    auth_response = cybersource.simple_authorization(total, currency, card, bill, False, reject=True)
    print(f"Authorization Response: \n {auth_response}")
    print("------End Authorization-------\n\n")

def check_params(required_keys, data, context="payload"):
    missing = [k for k in required_keys if k not in data or data[k] in (None, "", [])]
    if missing:
        print(f"Faltan campos en {context}: {', '.join(missing)}")
        sys.exit(1)