from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from django.utils.timezone import now


def dashboard(request):
    contacts = Contact.objects.all().order_by('-id')

    total_cards = contacts.count()
    today_cards = contacts.filter(created_at__date=now().date()).count()

    context = {
        'contacts': contacts,
        'total_cards': total_cards,
        'today_cards': today_cards
    }

    return render(request, 'dashboard.html', context)


def add_contact(request):
    if request.method == "POST":
        Contact.objects.create(
            company=request.POST.get('company'),
            owner=request.POST.get('owner'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
        )

    return redirect('Dashboard')


def delete_contact(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)
    contact.delete()
    return redirect('Dashboard')


def edit_contact(request, contact_id):
    contact = get_object_or_404(Contact, id=contact_id)

    if request.method == "POST":
        contact.company = request.POST.get('company')
        contact.owner = request.POST.get('owner')
        contact.email = request.POST.get('email')
        contact.phone = request.POST.get('phone')
        contact.address = request.POST.get('address')
        contact.save()

        return redirect('Dashboard')

    return render(request, 'edit.html', {'contact': contact})