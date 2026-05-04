import random


def get_terms_for_table():
    terms = []
    with open("./data/terms.csv", "r", encoding="utf-8") as file:
        cnt = 1
        for line in file.readlines()[1:]:
            term, definition, source = line.strip().split(";")
            terms.append([cnt, term, definition])
            cnt += 1
    return terms


def write_term(new_term, new_definition):
    new_term_line = f"{new_term};{new_definition};user"
    with open("./data/terms.csv", "r", encoding="utf-8") as file:
        existing_terms = [line.strip("\n") for line in file.readlines()]
        title = existing_terms[0]
        old_terms = existing_terms[1:]

    terms_sorted = old_terms + [new_term_line]
    terms_sorted.sort()

    new_terms = [title] + terms_sorted
    with open("./data/terms.csv", "w", encoding="utf-8") as file:
        file.write("\n".join(new_terms))


def get_terms_stats():
    db_terms = 0
    user_terms = 0
    definition_lengths = []

    with open("./data/terms.csv", "r", encoding="utf-8") as file:
        for line in file.readlines()[1:]:
            term, definition, added_by = line.strip().split(";")
            words = definition.split()
            definition_lengths.append(len(words))

            if "user" in added_by:
                user_terms += 1
            elif "db" in added_by:
                db_terms += 1

    stats = {
        "terms_all": db_terms + user_terms,
        "terms_own": db_terms,
        "terms_added": user_terms,
        "words_avg": sum(definition_lengths) / len(definition_lengths),
        "words_max": max(definition_lengths),
        "words_min": min(definition_lengths),
    }
    return stats


def get_random_term():
    terms = get_terms_for_table()
    random_term = random.choice(terms)

    return {
        "number": random_term[0],
        "term": random_term[1],
        "definition": random_term[2],
    }