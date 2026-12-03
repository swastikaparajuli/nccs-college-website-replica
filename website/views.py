from django.shortcuts import render, redirect
from .models import CarouselImage, ContactMessage, GalleryImage, AcademicProgram
from .forms import ContactForm
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

def home(request):
    carousel_images = CarouselImage.objects.filter(is_active=True) 
    #.filter(is_active=True) retrieves only active images.
    return render(request, 'website/home.html',{
        'carousel_images':carousel_images
    })
def about(request):
    return render(request, 'website/about.html')
def academics(request):
    programs = AcademicProgram.objects.filter(is_active =True)
    return render(request,'website/academics.html',{
        'programs' : programs
    })
def facilities(request):
    return render(request, 'website/facilities.html')
def gallery(request):
    gallery_images = GalleryImage.objects.filter(is_active = True)

    return render(request, 'website/gallery.html',{
        'gallery_images': gallery_images
    })
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been submitted successfully!')
            return redirect('contact')
    else:
            form = ContactForm()
    return render(request, 'website/contact.html',{
            'form':form
        })


def bitm(request):  
    return render(request, 'website/courses/bitm.html')


def bhm(request):
    return render(request, 'website/courses/bhm.html')


def bsccsit(request):
    return render(request, 'website/courses/bsccsit.html')


def bbm(request):
    return render(request, 'website/courses/bbm.html')


def bca(request):
    return render(request, 'website/courses/bca.html')

@staff_member_required
def dashboard(request):
    context = {
        'carousel_images': CarouselImage.objects.all(),
        'gallery_images': GalleryImage.objects.all(),
        'programs': AcademicProgram.objects.all(),
        'messages_list': ContactMessage.objects.all().order_by('-created_at'),

        'carousel_count': CarouselImage.objects.count(),
        'gallery_count': GalleryImage.objects.count(),
        'program_count': AcademicProgram.objects.count(),
        'message_count': ContactMessage.objects.count(),
    }

    return render(request, 'website/dashboard.html', context)