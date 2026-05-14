from rest_framework import serializers
from .models import PostClass, PostList



class PostClassSerializer(serializers.ModelSerializer):

	class Meta:
		model = PostClass
		fields = ["id", "class_name", "class_description"]


class PostListSerializer(serializers.ModelSerializer):

	class Meta:
		model = PostList
		fields = ["id", "post_title", "post_class", "post_description"]