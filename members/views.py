from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.template import loader
from .models import Member


def index(request):
    mymember=Member.objects.all().values()
    template = loader.get_template('all_members.html')
    context = {
        'mymembers': mymember,
    }
    return HttpResponse(template.render(context,request))
    
def details(request, id):
  mymember = Member.objects.get(id=id)
  template = loader.get_template('details.html')
  context = {
    'mymember': mymember,
  }
  return HttpResponse(template.render(context, request))   

def main(request):
   return render(request, 'main.html')
  
from django.shortcuts import render

def testing(request):
    mydata = Member.objects.all().order_by('firstname','-id').values()
    return render(request, 'template.html', {'mymembers': mydata})
