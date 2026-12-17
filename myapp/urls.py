from django.urls import path, include
from . import views
from .views import (StudentListView, StudentDetailView, StudentCreateView, StudentUpdateView, StudentDeleteView)
from .views import SignupView, CustomLoginView, CustomLogoutView
from .views import StudentAPIListView, StudentAPIUpdateView, StudentViewSet

from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import(SpectacularAPIView, SpectacularSwaggerView)

#app_name = "myapp"
#API Router
router = DefaultRouter()
router.register('student',
    StudentViewSet, basename='student')

urlpatterns = [
 # Student Management

    path('student_list/',StudentListView.as_view(), name ='student_list'),
    path('student_detail/<int:pk>/',StudentDetailView.as_view(), name ='student_detail'),
    path('student_create/',StudentCreateView.as_view(), name ='student_create'),
    path('student_update/<int:pk>/',StudentUpdateView.as_view(), name ='student_update'),
    path('student_delete/<int:pk>/',StudentDeleteView.as_view(), name ='student_delete'),

  # Authentication       
    path ('signup/', SignupView.as_view(), name='signup'),
    path('accounts/login/', CustomLoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', CustomLogoutView.as_view(), name='logout'),

 # Student API
    path('api/students/', StudentAPIListView.as_view(), name='student_api'),
    path('api/students/<int:pk>/', StudentAPIUpdateView.as_view(), name='student_api_update'),
    path('api/<str:version>/students/', include(router.urls)),
    path('api/token/', obtain_auth_token, name='api_token'),

  # API Documenation  
    path('api/schema/', SpectacularAPIView.as_view(api_version='v2'), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]