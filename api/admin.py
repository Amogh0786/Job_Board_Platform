from django.contrib import admin
from .models import User, EmployerProfile, CandidateProfile, JobListing, JobApplication

admin.site.register(User)
admin.site.register(EmployerProfile)
admin.site.register(CandidateProfile)
admin.site.register(JobListing)
admin.site.register(JobApplication)
