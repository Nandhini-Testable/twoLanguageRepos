"""Synthetic high cyclomatic complexity function."""


def route_shipment(
    weight_kg: float,
    fragile: bool,
    international: bool,
    express: bool,
    insurance: bool,
    hazmat: bool,
) -> str:
    if weight_kg <= 0:
        return "invalid"
    if hazmat and international:
        if express:
            return "hazmat-express-international"
        return "hazmat-international"
    if fragile and not insurance:
        if express:
            return "fragile-express-uninsured"
        return "fragile-uninsured"
    if international:
        if express:
            if insurance:
                return "intl-express-insured"
            return "intl-express"
        if weight_kg > 30:
            return "intl-heavy"
        return "intl-standard"
    if express:
        return "domestic-express"
    if weight_kg > 50:
        return "domestic-freight"
    return "domestic-parcel"