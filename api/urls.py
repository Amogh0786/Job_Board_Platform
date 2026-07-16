from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (RegisterView, LoginView, JobListingViewSet, 
                    JobApplicationViewSet, CandidateResumeUploadView)

router = DefaultRouter()
router.register(r'jobs', JobListingViewSet, basename='jobs')
router.register(r'applications', JobApplicationViewSet, basename='applications')

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('candidates/resume/', CandidateResumeUploadView.as_view(), name='resume-upload'),
    path('', include(router.urls)),
]
