from django.db.models.signals import post_save, pre_save, pre_delete, post_delete
from django.dispatch import receiver
from .models import Student

@receiver(post_save, sender=Student)
def student_created(sender, instance, created, **kwarghs):
    if created:
        print("New Student Created Successfully!")

@receiver(pre_save, sender=Student)
def student_before_save(sender, instance, **kwargs):
    print("Student is going to be saved!")

@receiver(pre_delete, sender=Student)
def student_before_delete(sender, instance, **kwargs):
    print("Student is going t be deleted!")

@receiver(post_delete, sender=Student)
def student_after_delete(sender, instance, **kwargs): 
    print("Stiudent Delete Successfully!")   