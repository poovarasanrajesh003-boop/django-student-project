from django.test import TestCase

from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from rest_framework.test import APITestCase

class StudentAPITest(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )
    def test_student_list(self):
        response = self.client.get(
            '/api/v1/students/student/'
        )
        self.assertEqual(response.status_code, 200)

    def test_student_create(self):
        self.client.force_authenticate(user=self.user)
        data = {
            'name': 'Test Student',
            'age': 20,
            'email': "test@gmail.com"
        }

        response = self.client.post(
            '/api/v1/students/student/',data
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['name'], 'Test Student')
        self.assertEqual(response.data['age'], 20)
# Create your tests here.
