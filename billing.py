class CustomerProfile:
    def __init__(self, user_id, email, password_hash, city, loyalty_points):
        self.user_id = user_id
        self.email = email
        self.password_hash = password_hash
        self.city = city
        self.loyalty_points = loyalty_points

def calculate_delivery_cost (city: str, weight_kg: float) -> float:

    base_rate = 80.0 if city == "Kyiv" else (50.0 if city == "Ivano-Frankivsk" else 110.0)
    return base_rate + (weight_kg * 12.0)
  
    base_rate = 50.0 if city == "Ivano-Frankivsk" else 110.0
    return base_rate + (weight_kg * 15.0)

def _invoice(status, amount, city, weight_kg):
    total = amount + calculate_delivery_cost(city, weight_kg)
    return {"status": status, "total": round(total, 2)}


def process_standard_invoice(amount: float, city: str, weight_kg: float, tax_rate: float = 0.20) -> dict:
    return _invoice("PROCESSED", amount * (1 + tax_rate), city, weight_kg)


def process_tax_exempt_invoice(amount: float, city: str, weight_kg: float) -> dict:
    return _invoice("TAX_EXEMPT", amount, city, weight_kg)