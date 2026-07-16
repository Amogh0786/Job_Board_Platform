from rest_framework import viewsets, generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework.parsers import MultiPartParser, FormParser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from django.contrib.auth import authenticate
from .models import User, EmployerProfile, CandidateProfile, JobListing, JobApplication
from .serializers import (UserSerializer, EmployerProfileSerializer, 
                          CandidateProfileSerializer, JobListingSerializer, 
                          JobApplicationSerializer, JobApplicationUpdateSerializer)

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if user:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({"token": token.key, "role": user.role})
        return Response({"error": "Invalid credentials"}, status=status.HTTP_400_BAD_REQUEST)

class IsEmployer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'employer'

class IsCandidate(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'candidate'

class JobListingViewSet(viewsets.ModelViewSet):
    queryset = JobListing.objects.filter(is_active=True).order_by('-created_at')
    serializer_class = JobListingSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['location']
    search_fields = ['title', 'description']

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsEmployer()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(employer=self.request.user.employer_profile)

class JobApplicationViewSet(viewsets.ModelViewSet):
    parser_classes = (MultiPartParser, FormParser)
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'employer':
            return JobApplication.objects.filter(job__employer=user.employer_profile)
        elif user.role == 'candidate':
            return JobApplication.objects.filter(candidate=user.candidate_profile)
        return JobApplication.objects.none()

    def get_serializer_class(self):
        if self.action in ['update', 'partial_update']:
            return JobApplicationUpdateSerializer
        return JobApplicationSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [IsCandidate()]
        elif self.action in ['update', 'partial_update']:
            return [IsEmployer()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(candidate=self.request.user.candidate_profile)

class CandidateResumeUploadView(generics.UpdateAPIView):
    serializer_class = CandidateProfileSerializer
    permission_classes = [IsCandidate]
    parser_classes = (MultiPartParser, FormParser)

    def get_object(self):
        return self.request.user.candidate_profile
