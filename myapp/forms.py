from django import forms
from .models import Student,Employee
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','age','email', 'resume', 'profile_photo']


        widgets = {'name':
                forms.TextInput(attrs={'class': 'form-control',
                                       'placeholder':'Enter ypur name'}),
            
    
            'age':
                forms.NumberInput(attrs={'class': 'form-control',
                                         'placeholder':'Enter your age'}),
            
    
            'email':
                forms.EmailInput(attrs={'class': 'form-control',
                                        'placeholder':'Enter ypur email'}),
            }      


    def clean_name(self):
            name = self.cleaned_data['name']
            if len(name.strip()) < 3:
                raise forms.ValidationError("Name must contain 3 characters")
            return name

    def clean_age(self):
            age = self.cleaned_data['age']
            if age < 18:
                raise forms.ValidationError("age must be 18 or above")
            return age

    def clean_email(self):
             email = self.cleaned_data['email']

             if not email.endswith('@gmail.com'):
                  raise forms.ValidationError("Please enter Gmail address") 
             return email     

    



class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name','age','salary','email','resume', 'profile_photo']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        

            'age':
            forms.NumberInput(attrs={'class': 'form-control'}),
        

            'email':
            forms.EmailInput(attrs={'class': 'form-control'}),

            'salary': forms.NumberInput(attrs={'class':'form-control'}),
        }
       

        lables = {'name':'Employee Full Name',
                 'age': 'Employee Age',
                 'email':'Employee Email'}

        error_messages = {
             'name':{'required':'Please enter your name',},
             'age':{'required':'Please enter your age',},
             'email':{'required':'Please enter your email',
                      'invalid': 'Enter a vaild email'},
        }

class SignupForm(UserCreationForm):
             
        class meta:
            model = User
            fields = ['username','password1', 'password2']

            widgets = {
                'username' :forms.TextInput(attrs={'class':'form-control'}),
                'password1' :forms.PasswordInput(attrs={'class':'form-control'}),
                'password2' :forms.PasswordInput(attrs={'class':'form-control'}),
            }
        def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                for field in self.fields.values():
                    field.widget.attrs.update({'class': 'form-control'})

             

