
def categories(request):
    categories = [
    "Technology",
    "Programming",
    "Django"
]
    return {'categories' : categories}