ALLOWED_KEYWORDS = [

    "order",
    "delivery",
    "complaint",
    "ticket",
    "MRI",
    "manual",
    "installation",
    "compliance",
    "FDA",
    "healthcare",
    "scanner",
    "equipment",
    "SOP",
    
]


def is_healthcare_query(user_query: str):

    query = user_query.lower()

    for keyword in ALLOWED_KEYWORDS:

        if keyword.lower() in query:

            return True

    return False