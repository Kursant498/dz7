from django.shortcuts import render
from apps.settings.models import BookInfo

# Create your views here.
def home(request):
    books = BookInfo.objects.all()
    return render(request, 'index.html', locals())