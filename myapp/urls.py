from django.urls import path, include
from . import views
from .views import (StudentListView, StudentDetailView, StudentCreateView, StudentUpdateView, StudentDeleteView)
from .views import SignupView, CustomLoginView, CustomLogoutView
from django.contrib.auth import views as auth_views

from .views import StudentAPIListView, StudentAPIUpdateView
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import(SpectacularAPIView, SpectacularSwaggerView)


#app_name = "myapp"

router = DefaultRouter()
router.register('student',
    StudentViewSet, basename='student')

urlpatterns = [
    path('',views.home, name='home'),

    path("post/details", views.details, name='details'),
    #path("post/<int:post_id>", views.detail, name="detail"),           #Dynamic url segments
    path("new_something_url", views.new_url_view, name="new_url"),     # redirect # reverse & named urls
    path("old_url", views.old_url_redirect,name="old_url"),
    path("static",views.static, name="static" ),
    path("travels",views.travels, name='travels'),
    
    #path("post/poovarasan",views.poovarasan, name='poovarasan'),
    
    path("student/",views.student_register, name='student_register'),
    path("employee/",views.employee_register, name='employee_register'),

    path('student_search/',views.student_search, name='student_search'),
    path('Employee_search/',views.Employee_search, name='Employee_search'),

    path("student_table/",views.student_table, name='student_table'),  
    path("emp_table/",views.emp_table, name='emp_table'),

    #path('student_edit/<int:id>/',views.student_edit, name='student_edit'),
    #path('student_delete/<int:id>/',views.student_delete, name='student_delete'),

    path('employee_edit/<int:id>/',views.employee_edit, name='employee_edit'),                                                                                                                                                                                                                                                                                                                                                                                                                                                                     # reverse & named urls    
   # path('employee_delete/<int:id>/',views.employee_delete, name='employee_delete'),

    path('all_details/',views.all_details, name='all_details'),
    #path('login', views.user_login, name="user_login"),

    path('student_list/',StudentListView.as_view(), name ='student_list'),
    path('student_detail/<int:pk>/',StudentDetailView.as_view(), name ='student_detail'),
    path('student_create/',StudentCreateView.as_view(), name ='student_create'),
    path('student_update/<int:pk>/',StudentUpdateView.as_view(), name ='student_update'),
    path('student_delete/<int:pk>/',StudentDeleteView.as_view(), name ='student_delete'),
         
    path ('signup/', SignupView.as_view(), name='signup'),
    path('accounts/login/', CustomLoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', CustomLogoutView.as_view(), name='logout'),

    path('api/students/', StudentAPIListView.as_view(), name='student_api'),
    path('api/students/<int:pk>/', StudentAPIUpdateView.as_view(), name='student_api_update'),
    path('api/<str:version>/students/', include(router.urls)),
    path('api/token/', obtain_auth_token, name='api_token'),
    path('api/schema/', SpectacularAPIView.as_view(api_version='v2'), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]