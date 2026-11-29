import secrets ,string

def generate_short_code(length:int=7)->str:
    characters=string.ascii_letters + string.digits # all character upper and lowercase with digits up to 9

    short_code=''.join([secrets.choice(characters) for i in range(length)])

    return short_code





