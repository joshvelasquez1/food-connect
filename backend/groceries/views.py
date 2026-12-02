from django.shortcuts import render

def grocery_page(request):
    return render(request, 'grocery.html')
