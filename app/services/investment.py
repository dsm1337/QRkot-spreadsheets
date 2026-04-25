from app.models.base import InvestmentInfo


def invest(
    from_object: InvestmentInfo,
    to_objects: list[InvestmentInfo]
) -> list[InvestmentInfo]:
    changed = 0
    for to_object in to_objects:
        amount = min(
            from_object.full_amount - from_object.invested_amount,
            to_object.full_amount - to_object.invested_amount
        )
        changed += 1
        for current_object in (from_object, to_object):
            current_object.invested_amount += amount
            current_object.close()
        if from_object.fully_invested:
            break
    return to_objects[:changed]
