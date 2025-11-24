from rest_framework import serializers
from .models import Blog, Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        
        
class BlogSerializer(serializers.ModelSerializer):
    # here comments or any verialble should be same as realted name
    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model  = Blog  
        fields = '__all__'   
