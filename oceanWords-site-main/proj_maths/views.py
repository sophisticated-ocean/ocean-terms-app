from django.shortcuts import render
from django.core.cache import cache
from . import terms_work


def index(request):
    return render(request, "index.html")


def terms_list(request):
    search_query = request.GET.get("q", "").strip().lower()
    terms = terms_work.get_terms_for_table()

    if search_query:
        terms = [
            term for term in terms
            if search_query in term[1].lower() or search_query in term[2].lower()
        ]

    context = {
        "terms": terms,
        "search_query": search_query,
    }

    return render(request, "term_list.html", context=context)


def add_term(request):
    return render(request, "term_add.html")


def send_term(request):
    if request.method == "POST":
        cache.clear()
        user_name = request.POST.get("name")
        new_term = request.POST.get("new_term", "").strip()
        new_definition = request.POST.get("new_definition", "").replace(";", ",").strip()

        context = {"user": user_name}

        if len(new_definition) == 0:
            context["success"] = False
            context["comment"] = "Описание должно быть не пустым"
        elif len(new_term) == 0:
            context["success"] = False
            context["comment"] = "Термин должен быть не пустым"
        else:
            context["success"] = True
            context["comment"] = "Ваш термин принят"
            terms_work.write_term(new_term, new_definition)

        if context["success"]:
            context["success-title"] = ""

        return render(request, "term_request.html", context)

    return add_term(request)


def show_stats(request):
    stats = terms_work.get_terms_stats()
    return render(request, "stats.html", stats)


def quiz(request):
    random_term = terms_work.get_random_term()
    request.session["quiz_answer"] = random_term["term"]

    return render(request, "quiz.html", context={"question": random_term})


def check_quiz(request):
    if request.method == "POST":
        user_answer = request.POST.get("answer", "").strip().lower()
        correct_answer = request.session.get("quiz_answer", "").strip().lower()

        context = {
            "user_answer": user_answer,
            "correct_answer": request.session.get("quiz_answer", ""),
            "is_correct": user_answer == correct_answer,
        }

        return render(request, "quiz_result.html", context)

    return quiz(request)

def random_term(request):
    term = terms_work.get_random_term()
    return render(request, "random_term.html", context={"term": term})