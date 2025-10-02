from django.shortcuts import render
from .models import Tag, Catorogy, Products
# Create your views here.


def Menu(request):
    PRODUCTS = Products.objects.all()

    Ice_Cream = Catorogy.objects.filter(Name="Ice Cream").first()
    Fast_Food = Catorogy.objects.filter(Name="Fast_Food").first()
    Dessert = Catorogy.objects.filter(Name="Dessert").first()
    Cakes = Catorogy.objects.filter(Name="Cakes").first()
    Cold_Drinks = Catorogy.objects.filter(Name="Cold_Drinks").first()
    HOT_Drinks = Catorogy.objects.filter(Name="Hot_Drinks").first()


    ICE_CREAM = PRODUCTS.filter(catorogy=Ice_Cream)
    FAST_FOODS = PRODUCTS.filter(catorogy=Fast_Food)
    DESSERT = PRODUCTS.filter(catorogy=Dessert)
    CAKES = PRODUCTS.filter(catorogy=Cakes)
    COLD_DRINKS = PRODUCTS.filter(catorogy=Cold_Drinks)
    HOT_DRINKS = PRODUCTS.filter(catorogy=HOT_Drinks)

    context = {
        "ICE_CREAM": ICE_CREAM,
        "FAST_FOODS": FAST_FOODS,
        "DESSERT": DESSERT,
        "CAKES": CAKES,
        "COLD_DRINKS": COLD_DRINKS,
        "HOT_DRINKS": HOT_DRINKS,
        "PRODUCTS" : PRODUCTS
    }

    return render(request, "index.html", context)



