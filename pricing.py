def quote(nights: int, nightly_rate: int, cleaning_fee: int, deposit: int) -> dict:
    if nights < 0:
        raise ValueError('Invalid stay length')
    total = nights * (nightly_rate + cleaning_fee) + deposit
    return {'total': total, 'deposit': deposit}
