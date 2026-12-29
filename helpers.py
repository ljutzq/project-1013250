import secrets

# check each movie title for a match
def linear_search(movies, query):
    results = []

    for movie in movies:
        if query.lower() in movie["title"].lower():
            results.append(movie)
            
    return results

# generate a random booking reference
def generate_reference():
    return "OFF-" + secrets.token_hex(8).upper()

# check if the customer entered a valid name
def valid_name(name):
    if not name:
        return False

    for character in name:
        if not character.isalpha() and character not in " '-":
            return False

    return any(character.isalpha() for character in name)