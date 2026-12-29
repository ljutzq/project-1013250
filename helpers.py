import secrets

def linear_search(movies, query):
    results = []

    for movie in movies:
        if query.lower() in movie["title"].lower():
            results.append(movie)


    return results

def generate_reference():
    return "OFF-" + secrets.token_hex(8).upper()

def valid_name(name):
    if not name:
        return False

    for character in name:
        if not character.isalpha() and character not in " '-":
            return False

    return any(character.isalpha() for character in name)