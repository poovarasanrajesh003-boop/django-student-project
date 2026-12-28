from django.shortcuts import render, redirect
from django.urls import  reverse_lazy
from django.db.models import Q

from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from django.views.generic import (ListView, DetailView, CreateView, UpdateView, DeleteView)
from rest_framework.generics import (ListCreateAPIView, RetrieveUpdateDestroyAPIView)
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .models import Student
from .forms import StudentForm, SignupForm
from .serializers import StudentSerializer
from .permissions import IsOwerOrReadOnly
from .pagination import StudentPagination


#Class-Based View

    #ListView
class StudentListView (LoginRequiredMixin, ListView):
    model = Student
    template_name = 'student_list.html' 
    context_object_name ='students'

    def get_queryset(self):
        search = self.request.GET.get('search')
        age = self.request.GET.get('age')
        students = Student.objects.filter(age__gte=18)

        if search:
            students = students.filter(
                Q(name__icontains=search) |
                Q(email__icontains=search)
            ) 
        if age: students = students.filter(age=age)

        return students 

    def get_context_data(self, **kwargs):
            context = super().get_context_data(**kwargs)
    
            context['total_students'] = Student.objects.count()
            return context 

    #DetailsView
class StudentDetailView( LoginRequiredMixin, DetailView):
    model = Student
    template_name = 'student_detail.html'
    context_object_name = 'student'
    

    #CreateView
class StudentCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model =Student
    form_class = StudentForm
    template_name = 'student_form.html'
    success_url = reverse_lazy('student_list')
    permission_required = 'myapp.add_student'

    #UpdateView
class StudentUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model =Student
    form_class = StudentForm
    template_name = 'student_form.html'
    success_url = reverse_lazy('student_list')
    permission_required = 'myapp.change_student'

    #DeleteView
class StudentDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model =Student
    template_name = 'student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
    permission_required = 'myapp.delete_student'



#Signup
class SignupView(CreateView):
    form_class = SignupForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        messages.success(self.request, 'Registration Successful!')
        return super().form_valid(form)

#Login
class CustomLoginView(LoginView): 
    def form_valid(self, form):
        messages.success(self.request, 'Welcome! Login Successful!') 
        return super().form_valid(form)  

#Logout
class CustomLogoutView(LogoutView):
    def post(self, request, *args, **kwargs):
        logout(request)
        messages.success(request, 'Logout Successful! See you again.') 
        return redirect('login') 


#RestFramework
#API list & create
class StudentAPIListView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer 
    permission_classes = [IsOwerOrReadOnly]

def perform_create(self, serializer):
    serializer.save(user=self.request.user)

# API Retrieve, Update & Delete
class StudentAPIUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsOwerOrReadOnly]

#API Viewset
@method_decorator(cache_page(60), name='dispatch')
class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    """permission_classes = [IsAdminUser]
    permission_classes = [AllowAny]
    permission_classes = [IsAuthenticatedOrReadOnly]"""
    permission_classes =[IsOwerOrReadOnly]
    filter_backends = [SearchFilter, DjangoFilterBackend, OrderingFilter]
    ordering_fields = ['name', 'age']
    search_fields = ['name', 'email']
    filterset_fields = ['age']
    pagination_class = StudentPagination

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        if self.request.version == 'v1':
            return Student.objects.filter(age__gte=18)
        return Student.objects.all() 

   
    
# Create your views here.
