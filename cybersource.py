import httptools

client_reference_information_authorization = {
    "code": "AUTHORIZATION"
}

client_reference_information_sale = {
    "code": "AUTHORIZATION_AND_CAPTURE"
}

client_reference_reject = {
    "code": "REJECT"
}

def payment_information(card: dict):
    payment_information = {
        "card": card
    }
    return payment_information

def order_information(total: str, currency: str, bill: dict):
    orderInformation = {
        "amountDetails": {
            "totalAmount": total,
            "currency": currency
        },
        "billTo": bill
    }
    return orderInformation

def simple_authorization(total: str, currency: str, card: dict, bill: dict, is_capture: bool, reject: bool = False):
    clientReferenceInformation = client_reference_information_sale if is_capture else client_reference_information_authorization
    if reject:
        clientReferenceInformation = client_reference_reject

    body = {
        "clientReferenceInformation": clientReferenceInformation,
        "processingInformation": {"capture": is_capture},
        "paymentInformation": payment_information(card),
        "orderInformation": order_information(total, currency, bill),
    }
    method = "post"
    path = "/pts/v2/payments"

    return httptools.call(method= method, path= path, body= body)

def capture(total: str, currency: str, payment_id: str):
    body = {
        "clientReferenceInformation": {
            "code": "CAPTURE"
        },
        "orderInformation": {
            "amountDetails": {
                "totalAmount": total,
                "currency": currency
            }
        }
    }
    method = "post"
    path = f"/pts/v2/payments/{payment_id}/captures"

    return httptools.call(method= method, path= path, body= body)

def reversal(total: str, reason: str, payment_id: str):
    body = {
        "clientReferenceInformation": {
            "code": "REVERSAL"
        },
        "reversalInformation": {
            "amountDetails": {
                "totalAmount": total
            },
        "reason": reason
        }
    }
    method = "post"
    path = f"/pts/v2/payments/{payment_id}/reversals"

    return httptools.call(method= method, path= path, body= body)

def refund(totalAmount: str, currency: str, payment_id: str):
    body = {
        "clientReferenceInformation": {
            "code": "REFUND_PAYMENT"
        },
        "orderInformation": {
            "amountDetails": {
                "totalAmount": totalAmount,
                "currency": currency,
            }
        }
    }
    method = "post"
    path = f"/pts/v2/payments/{payment_id}/refunds"

    return httptools.call(method= method, path= path, body= body)
