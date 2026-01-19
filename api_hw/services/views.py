from django.http import JsonResponse
import random

FORTUNES = [
    "Сьогодні на вас чекає успіх!",
    "Будьте уважні до деталей.",
    "Чудовий день для нових починань.",
    "Відпочиньте, ви це заслужили.",
    "На вас чекає приємний сюрприз увечері."
]

POEMS = [
    {"id": 1, "author": "Шевченко", "theme": "Freedom", "title": "Заповіт", "text": "Як умру, то поховайте..."},
    {"id": 2, "author": "Шевченко", "theme": "Nature", "title": "Садок вишневий", "text": "Садок вишневий коло хати..."},
    {"id": 3, "author": "Франко", "theme": "Life", "title": "Каменярі", "text": "Я бачив дивний сон..."},
    {"id": 4, "author": "Леся Українка", "theme": "Hope", "title": "Contra Spem Spero", "text": "Гетьте, думи, ви хмари осінні..."},
    {"id": 5, "author": "Стус", "theme": "Freedom", "title": "Як добре те", "text": "Як добре те, що смерті не боюсь я..."},
]

def fortune(request):
    selected_fortune = random.choice(FORTUNES)
    return JsonResponse({"fortune": selected_fortune}, json_dumps_params={'ensure_ascii': False})

def random_num(request):
    return JsonResponse({"number": random.randint(1, 100)})

def random_range(request, start, end):
    try:
        if start > end:
             return JsonResponse({"error": "Початок має бути меншим за кінець"}, status=400, json_dumps_params={'ensure_ascii': False})
        number = random.randint(start, end)
        return JsonResponse({"number": number, "range": f"{start}-{end}"})
    except ValueError:
        return JsonResponse({"error": "Помилка значень"}, status=400, json_dumps_params={'ensure_ascii': False})

def random_set(request, count):
    numbers = [random.randint(1, 100) for _ in range(count)]
    return JsonResponse({"numbers": numbers, "count": count})

def poem_random(request):
    poem = random.choice(POEMS)
    return JsonResponse(poem, json_dumps_params={'ensure_ascii': False})

def poem_by_author_random(request, author_name):
    filtered = [p for p in POEMS if p['author'].lower() == author_name.lower()]
    if filtered:
        return JsonResponse(random.choice(filtered), json_dumps_params={'ensure_ascii': False})
    return JsonResponse({"error": "Автор не знайдений"}, status=404, json_dumps_params={'ensure_ascii': False})

def poem_by_theme_random(request, theme_name):
    filtered = [p for p in POEMS if p['theme'].lower() == theme_name.lower()]
    if filtered:
        return JsonResponse(random.choice(filtered), json_dumps_params={'ensure_ascii': False})
    return JsonResponse({"error": "Тема не знайдена"}, status=404, json_dumps_params={'ensure_ascii': False})

def list_poems_by_author(request, author_name):
    filtered = [p['title'] for p in POEMS if p['author'].lower() == author_name.lower()]
    return JsonResponse({"author": author_name, "poems": filtered}, json_dumps_params={'ensure_ascii': False})

def list_all_authors(request):
    authors = list(set([p['author'] for p in POEMS]))
    return JsonResponse({"authors": authors}, json_dumps_params={'ensure_ascii': False})

def list_all_themes(request):
    themes = list(set([p['theme'] for p in POEMS]))
    return JsonResponse({"themes": themes}, json_dumps_params={'ensure_ascii': False})

def list_poems_by_theme(request, theme_name):
    filtered = [p['title'] for p in POEMS if p['theme'].lower() == theme_name.lower()]
    return JsonResponse({"theme": theme_name, "poems": filtered}, json_dumps_params={'ensure_ascii': False})