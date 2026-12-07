from catalog import LISTINGS
from pricing import quote


def booking_quote(listing_id: str, nights: int) -> dict:
    return quote(nights, **LISTINGS[listing_id])
