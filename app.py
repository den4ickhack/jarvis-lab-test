from catalog import LISTINGS
from pricing import quote


def booking_quote(listing_id: str, nights: int) -> dict:
    if listing_id not in LISTINGS:
        raise ValueError('Unknown listing')
    return quote(nights, **LISTINGS['studio'])
