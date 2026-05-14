from django.urls import path
from . import views


urlpatterns = [

	path('', views.home_view, name="home_page"),
	path('login/', views.login_api_view, name="login_api"),
	path('create/', views.CreatePostClass.as_view(), name="create_list_class"),
	path('create_list/', views.CreatePostList.as_view(), name="create_list")

]