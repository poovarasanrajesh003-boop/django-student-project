from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.urls import reverse, reverse_lazy
from .forms import StudentForm, EmployeeForm, SignupForm
from .models import Student, Employee 
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.views.generic import (ListView, DetailView, CreateView, UpdateView, DeleteView)
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .serializers import StudentSerialilzer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny, IsAuthenticatedOrReadOnly
from .permissions import IsOwerOrReadonly
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .pagination import StudentPagination

from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page



def details (request):
    return HttpResponse("you are views post page")

def detail (request, post_id):                                         #Dynamic URL segments
    return HttpResponse(f"you are views post detail page. And id is {post_id}")    
    
def old_url_redirect(request):
    return redirect(reverse("myapp:new_url"))

def new_url_view(request):
    return HttpResponse("this is the new URL")

def static (request):
    return render(request,"static.html")

def travels(request):
    return render(request,"travels.html")

def home(request):
    students = Student.objects.all()
    print("Total Student:", students.count())
    return render(request,"home.html", {'students': students})


#Student register & Create
def student_register(request):

    if request.method =='POST':
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Student Registed SuccessFully")
            return redirect('student_register')
    else:
            form = StudentForm()
            
    students = Student.objects.all()
    return render (request, 'student_register.html',{'form':form, 'students':students})

#Employee rigester & Create
def employee_register(request):

    if request.method =='POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_register')
    else:
            form = EmployeeForm()

    return render (request, 'employee_register.html',{'form':form})

#Student Details Display & Read
"""def student_table (request):
     students = Student.objects.all()
     #print("Total Students:", students.count())
     return render(request,'student_table.html',{'students':students})"""

# Employee Details Display & Read
def emp_table (request):
     employees = Employee.objects.all()
     #print("Total Employees:", employees.count())
     return render(request,'emp_table.html',{'employees':employees})

#Stuent Search
def student_search(request):
     query = request.GET.get('q')
     students = Student.objects.none()
     if query:
          students = Student.objects.filter(name__icontains=query)
     return render(request,'student_search.html',{'students':students})

#Employee Search
def Employee_search(request):
     query = request.GET.get('q')
     employees = Employee.objects.none()
     if query:
        employees = Employee.objects.filter(name__icontains=query)
     return render(request,'employee_search.html',{'employees':employees})

#Student Edit Function (Website) & Update

def student_edit(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
         form = StudentForm(instance=student)

         return render (request,'student_edit.html',{'form':form})


# Student Delete (Website)
def student_delete(request, id):
     student = get_object_or_404(Student, id=id)

     if request.method=='POST':
          student.delete()
          return redirect('home')

     return render(request, 'student_delete.html',{
          'student':student
     })


#Employee Edit Function (Website) & Update

def employee_edit(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
         form = EmployeeForm(instance=employee)

         return render (request,'employee_edit.html',{'form':form})


# Employee Delete (Website)
def employee_delete(request, id):
     employee = get_object_or_404(Employee, id=id)

     if request.method=='POST':
          employee.delete()
          return redirect('home')

     return render(request, 'employee_delete.html',{
          'employee':employee
     })


 #Student, Employee All Details

def all_details(request):
    students = Student.objects.all()
    employees = Employee.objects.all()

    return render (request, 'all_details.html',{
         'students': students,
         'employees': employees
    })

    # Login Page

def user_login(request):
    if request.method =='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user = authenticate(request, username = username, password = password)

        if user is not None:
            login(request, user)
            return redirect('travels')
        else:
            return render(request, 'login.html',{'error': 'Invalid Username or Password'})

    return render(request, 'login.html')

#ORM
def student_table(request):
    students = Student.objects.all()
    #Search 
    search = request.GET.get('search')
    if search:
        students = students.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search)
        )
    #Age Filter
    age = request.GET.get('age','').strip()
    if age:
        students= students.filter(age=int(age))

    #Sorting
    sort = request.GET.get ('sort')  
    if sort: 
        students = students.order_by(sort) 

    paginator = Paginator (students, 5)
    page_number = request.GET.get('page')

    students = paginator.get_page(page_number)

    return render(request,'student_table.html', {'students': students})


#Class-Based View
    #ListView
class StudentListView (LoginRequiredMixin, ListView):
    model = Student
    template_name = 'student_list.html' 
    context_object_name ='students'

    def get_queryset(self):
        return Student.objects.filter(age__gte=18)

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

class SignupView(CreateView):
    form_class = SignupForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        messages.success(self.request, 'Registration Successful!')
        return super().form_valid(form)

class CustomLoginView(LoginView): 
    def form_valid(self, form):
        messages.success(self.request, 'Welcome! Login Successful!') 
        return super().form_valid(form)  

class CustomLogoutView(LogoutView):
    def post(self, request, *args, **kwargs):
        logout(request)
        messages.success(request, 'Logout Successful! See you again.') 
        return redirect('login') 


#RestFramework
class StudentAPIListView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerialilzer  


class StudentAPIUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerialilzer 



@method_decorator(cache_page(60), name='dispatch')
class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerialilzer
    """permission_classes = [IsAdminUser]
    permission_classes = [AllowAny]
    permission_classes = [IsAuthenticatedOrReadOnly]"""
    permission_classes =[IsOwerOrReadonly]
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
