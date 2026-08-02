def liver_gender_encoder(gender: str) -> int:
    mapping = {
        "Male": 1,
        "Female": 0
    }

    return mapping[gender]

def cardio_gender_encoder(gender: str) -> int:
    mapping = {
        "Male": 2,
        "Female": 1
    }

    return mapping[gender]

def bool_to_int(value: bool) -> int:
    return int(value)

def cholesterol_to_category(value: float) -> int:
    if value < 200:
        return 1
    elif value <= 239:
        return 2
    else:
        return 3

def glucose_to_category(value: float) -> int:
    if value < 100:
        return 1
    elif value <= 125:
        return 2
    else:
        return 3

