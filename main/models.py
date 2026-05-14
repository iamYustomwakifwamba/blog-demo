from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin

# Create your models here.

class CustomUserManager(BaseUserManager):
	def _create_user(self, email, firstname=None, lastname=None, password=None, **extra_fields):

		if not email:
			raise ValueError("Email must be set")

		email = self.normalize_email(email)
		user = self.model(

				email=email,
				firstname=firstname,
				lastname=lastname,
				**extra_fields
			)

		user.set_password(password)
		user.save(using=self._db)
		return user

	def create_superuser(self, email, firstname=None, lastname=None, password=None, **extra_fields):
		extra_fields.setdefault("is_superuser", True)
		extra_fields.setdefault("is_staff", True)

		if extra_fields.get("is_staff") is not True:
			raise ValueError("Admin must have staff permsissions")

		if extra_fields.get("is_superuser") is not True:
			raise ValueError("Admin must have Superuser permsissions")

		return self._create_user(

				email=email,
				firstname=firstname,
				lastname=lastname,
				password=password,
				**extra_fields
			)


	def create_user(self, email, firstname=None, lastname=None, password=None, **extra_fields):
		extra_fields.setdefault("is_staff", False)
		extra_fields.setdefault("is_superuser", False)
		return self._create_user(

				email=email,
				firstname=firstname,
				lastname=lastname,
				password=password,
				**extra_fields
			)


class CustomUser(AbstractBaseUser, PermissionsMixin):
	email = models.EmailField(unique=True, null=False, blank=False)
	firstname = models.CharField(max_length=15, unique=False, null=True, blank=True)
	lastname = models.CharField(max_length=20, unique=False, null=True, blank=True)
	password = models.CharField(max_length=10, unique=False, null=False, blank=False)
	is_staff = models.BooleanField(default=False)
	is_active = models.BooleanField(default=True)

	objects = CustomUserManager()

	USERNAME_FIELD = 'email'
	REQUIRED_FIELDS = []

	def __str__(self):
		return self.email

class PostClass(models.Model):
	class_name = models.CharField(max_length=100, null=False, blank=False, unique=True)
	class_description = models.CharField(max_length=100, null=True, blank=True)

	def __str__(self):
		return self.class_name

class PostList(models.Model):
	post_title = models.CharField(max_length=500, null=False, blank=False, unique=False)
	post_description = models.TextField(null=True, blank=True)
	post_class = models.ForeignKey(PostClass, on_delete=models.CASCADE)
	created_at = models.DateTimeField(auto_created=True)

	def __str__(self):
		self.post_title



