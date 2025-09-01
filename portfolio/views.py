from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Project, Skill
from .forms import ContactForm

# Home page with projects and skills
class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/home.html'
    context_object_name = 'projects'

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/project_detail.html'
    context_object_name = 'project'

# Contact form view
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent!")
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, 'portfolio/contact.html', {'form': form})
