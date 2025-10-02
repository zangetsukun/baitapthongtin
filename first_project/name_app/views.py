from django.shortcuts import render, get_object_or_404,redirect
from django.http import HttpResponse
from .forms import GameForm

from name_app.models import Browse, Details,Browse2,Browse_details, Minecraft, Category,Game,Deltails_game,OtherGame


# Create your views here.
def index(request):
    return render(request,"index.html")




def details(request):
    accDetails = Details.objects.all()
    accDetails2 = OtherGame.objects.all()
    context = {
        'title': "Featured Games",
        'accDetails': accDetails,
        "accDetails2": accDetails2,

    }
    return render(request, "details.html", context=context)



def browse(request):
    categories = Category.objects.all()
    selected_category = request.GET.get('category')
    accBrowse2 = Browse2.objects.all()

    if selected_category:
        accBrowse = Browse.objects.filter(category__name=selected_category)
    else:
        accBrowse = Browse.objects.all()

    context = {
        'title': "Browse Games",
        'accBrowse': accBrowse,
        'categories': categories,
        'accBrowse2': accBrowse2,

    }
    return render(request, "browse.html", context=context)


def category_details(request, pk):
    browse = get_object_or_404(Browse, pk=pk)
    browse_details_in_category = Browse_details.objects.filter(category=browse.category)

    dic = {
        'title': 'Browse',
        'browse': browse,
        'browse_details_in_category': browse_details_in_category,
    }
    return render(request, "category_details.html", context=dic)
def profile(request):
    return render(request,"profile.html")
def streams(request):
    games = Game.objects.all()
    return render(request, "streams.html", {"games": games})

def game_create(request):
    if request.method == "POST":
        form = GameForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("streams")
    else:
        form = GameForm()
    return render(request, "game_form.html", {"form": form, "title": "Add Game"})

def game_update(request, pk):
    game = get_object_or_404(Game, pk=pk)
    if request.method == "POST":
        form = GameForm(request.POST, request.FILES, instance=game)
        if form.is_valid():
            form.save()
            return redirect("streams")
    else:
        form = GameForm(instance=game)
    return render(request, "game_form.html", {"form": form, "title": "Edit Game"})

def game_delete(request, pk):
    game = get_object_or_404(Game, pk=pk)
    if request.method == "POST":
        game.delete()
        return redirect("streams")
    return render(request, "game_confirm_delete.html", {"game": game})

