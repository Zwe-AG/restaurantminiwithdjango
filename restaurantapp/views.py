from django.shortcuts import render, get_object_or_404,redirect
from .models import PhotoItem
from django.views.generic.base import TemplateView
from django.core.mail import send_mail
from .forms import ContactForm
from django.urls import reverse

class HomeView(TemplateView):
    template_name = 'home.html'

class AboutView(TemplateView):
    template_name = 'about.html'
    
    
class TeamView(TemplateView):
    template_name = 'team.html'

def photo_list(request):

    # GET パラメータ取得
    keyword = request.GET.get('title')

    # 全データ
    items = PhotoItem.objects.all().order_by('-created_at')

    # フィルター（title 部分一致）
    if keyword:
        items = items.filter(title__icontains=keyword)

    return render(request, 'menu.html', {
        'items': items,
        'keyword': keyword,
    })

def photo_detail(request, pk):
    item = get_object_or_404(PhotoItem, pk=pk)
    return render(request, 'menu_detail.html', {'item': item})


def contact(request):
    sent = False

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():

            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            # ここでターミナルにメールが表示される
            send_mail(
                subject=f"Contact from {name}",
                message=f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}",
                from_email=None,  
                recipient_list=["test@example.com"],  
            )

            return redirect(reverse("restaurantapp:contact_success",kwargs={"name": name}))
    else:
        form = ContactForm()

    return render(request, "contact.html", {
        "form": form,
        "sent": sent,
    })

def contact_success(request, name):
    return render(request, "contact_success.html", {"name": name})
