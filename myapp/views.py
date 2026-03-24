from django.http import HttpResponse

def home(request):
    return HttpResponse("LR9 vykonana! Fedorov Andrii, variant 21")

def about(request):
    return HttpResponse("About page. Django project DP_Fedorov.")