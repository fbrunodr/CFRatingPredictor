import logging
from functools import cache
from typing import Optional

from source.User.User import Region, User

SUPER_NERDS = {
    "China", "Japan", "South Korea", "Russia", "United States",
    "Hong Kong", "Taiwan", "Singapore"
}

WESTERN_EUROPE = {
    "Austria", "Belgium", "Denmark", "Finland", "France", "Germany",
    "Greece", "Ireland", "Italy", "Luxembourg", "Netherlands", "Norway",
    "Portugal", "Spain", "Sweden", "Switzerland", "United Kingdom",
    "Iceland", "Vatican", "Greenland", "Cyprus", "Malta", "Jersey"
}

EASTERN_EUROPE = {
    "Albania", "Belarus", "Bosnia and Herzegovina", "Bulgaria", "Croatia",
    "Czechia", "Estonia", "Hungary", "Latvia", "Lithuania", "Moldova",
    "North Macedonia", "Poland", "Romania", "Serbia", "Slovakia", "Slovenia",
    "Ukraine"
}

MIDDLE_EAST = {
    "Bahrain", "Iraq", "Israel", "Jordan", "Kuwait", "Lebanon",
    "Oman", "Palestinian Territory", "Qatar", "Saudi Arabia", "Syria",
    "United Arab Emirates", "Yemen"
}

PERSIAN = {
    "Afghanistan", "Armenia", "Azerbaijan", "Georgia", "Iran", "Kazakhstan",
    "Kyrgyzstan", "Tajikistan", "Turkmenistan", "Uzbekistan", "Türkiye"
}

NORTH_AFRICA = {"Algeria", "Egypt", "Libya", "Morocco", "Sudan", "Tunisia"}

SOUTHEAST_ASIA = {
    "Brunei", "Cambodia", "Indonesia", "Laos", "Malaysia", "Myanmar",
    "Philippines", "Thailand", "Timor Leste", "Vietnam"
}

LATAM = {
    "Bolivia", "Chile", "Colombia", "Costa Rica", "Cuba",
    "Dominican Republic", "Ecuador", "El Salvador", "Guatemala",
    "Honduras", "Mexico", "Nicaragua", "Panama", "Paraguay", "Peru",
    "Uruguay", "Venezuela", "Antigua and Barbuda", "Belize", "Jamaica"
}

SOUTH_AFRICA = {
    "South Africa", "Angola", "Benin", "Botswana", "Burkina Faso",
    "Burundi", "Cameroon", "Cape Verde", "Central African Republic",
    "Chad", "Comoros", "Congo", "Democratic Republic of the Congo",
    "Djibouti", "Equatorial Guinea", "Eritrea", "Ethiopia", "Gabon",
    "Gambia", "Ghana", "Guinea", "Guinea-Bissau", "Ivory Coast",
    "Kenya", "Lesotho", "Liberia", "Madagascar", "Malawi", "Mali",
    "Mauritania", "Mauritius", "Mayotte", "Mozambique", "Namibia",
    "Niger", "Nigeria", "Rwanda", "Sao Tome and Principe", "Senegal",
    "Seychelles", "Sierra Leone", "Somalia", "South Sudan", "Swaziland",
    "Tanzania", "Togo", "Uganda", "Zambia", "Zimbabwe"
}


@cache
def country_to_region(country: Optional[str]) -> Region:
    if country is None:
        return Region.OTHER_OR_UNKNOWN

    if country in SUPER_NERDS:
        return Region.SUPER_NERDS
    elif country == "India":
        return Region.INDIA
    elif country in {"Brazil", "Argentina"}:
        return Region.BRATINA
    elif country == "Canada":
        return Region.CANADA
    elif country in {"Australia", "New Zealand"}:
        return Region.AUSTRAZEALAND
    elif country in WESTERN_EUROPE:
        return Region.WESTERN_EUROPE
    elif country in EASTERN_EUROPE:
        return Region.EASTERN_EUROPE
    elif country in PERSIAN:
        return Region.PERSIAN
    elif country in MIDDLE_EAST:
        return Region.MIDDLE_EAST
    elif country in NORTH_AFRICA:
        return Region.NORTH_AFRICA
    elif country in SOUTH_AFRICA:
        return Region.SOUTH_AFRICA
    elif country in LATAM:
        return Region.LATAM
    elif country in SOUTHEAST_ASIA:
        return Region.SOUTHEAST_ASIA
    else:
        logging.warning(f"Unknown country: {country}")
        return Region.OTHER_OR_UNKNOWN


def map_user(user: dict) -> User:
    return User(
        handle=user['handle'],
        region=country_to_region(user['country'] if 'country' in user else None),
        account_creation_time=user['registrationTimeSeconds'],
    )