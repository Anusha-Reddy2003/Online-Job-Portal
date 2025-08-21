from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Q
from .models import Job, Application
from .forms import JobForm, ApplicationForm
from accounts.models import Profile

def home(request):
    jobs = Job.objects.filter(is_active=True)[:6]
    return render(request, 'jobs/home.html', {'jobs': jobs})

def job_list(request):
    q = request.GET.get('q', '')
    jobs = Job.objects.filter(is_active=True)
    if q:
        jobs = jobs.filter(Q(title__icontains=q) | Q(location__icontains=q) | Q(description__icontains=q))
    return render(request, 'jobs/job_list.html', {'jobs': jobs, 'q': q})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    applied = False
    if request.user.is_authenticated:
        applied = Application.objects.filter(job=job, applicant=request.user).exists()
    return render(request, 'jobs/job_detail.html', {'job': job, 'applied': applied})

@login_required
def job_create(request):
    # Only employers can create jobs
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        return HttpResponseForbidden("Create a profile first.")
    if profile.role != 'employer':
        return HttpResponseForbidden("Only employers can post jobs.")
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = request.user
            job.save()
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm()
    return render(request, 'jobs/job_form.html', {'form': form, 'mode': 'Create'})

@login_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.company != request.user:
        return HttpResponseForbidden("You don't own this job posting.")
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm(instance=job)
    return render(request, 'jobs/job_form.html', {'form': form, 'mode': 'Edit'})

@login_required
def apply_to_job(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        return HttpResponseForbidden("Create a profile first.")
    if profile.role != 'candidate':
        return HttpResponseForbidden("Only candidates can apply to jobs.")
    if Application.objects.filter(job=job, applicant=request.user).exists():
        return render(request, 'jobs/application_success.html', {'job': job, 'duplicate': True})
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            app = form.save(commit=False)
            app.job = job
            app.applicant = request.user
            app.save()
            return render(request, 'jobs/application_success.html', {'job': job, 'duplicate': False})
    else:
        form = ApplicationForm()
    return render(request, 'jobs/job_detail.html', {'job': job, 'form': form})