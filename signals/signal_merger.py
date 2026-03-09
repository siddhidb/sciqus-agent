def merge_signals(internal_signals: dict, external_signals: dict):
    """
    Merge normalized internal + external signals.
    External signals override duplicates.
    """

    merged = {}

    if internal_signals:
        merged.update(internal_signals)

    if external_signals:
        merged.update(external_signals)

    return merged