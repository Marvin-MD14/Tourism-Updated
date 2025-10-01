from django.shortcuts import render

def index(request):
    return render(request, "index.html")
    
def index2(request):
    return render(request, "index2.html")
    
def index3(request):
    return render(request, "index3.html")
    
def about(request):
    return render(request, "about.html")
    
def destination(request):
    return render(request, "destination.html")
    
def destinationDetails(request):
    return render(request, "destinationDetails.html")
    
def tour(request):
    return render(request, "tour.html")
    
def tourDetails(request):
    return render(request, "tourDetails.html")
    
def blog(request):
    return render(request, "blog.html")
    
def blogDetails(request):
    return render(request, "blogDetails.html")
    
def contact(request):
    return render(request, "contact.html")
    