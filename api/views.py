from django.shortcuts import render, get_object_or_404
# from django.http import JsonResponse

# importing from other app 
from app_name.models import student_record

from .serializers import Student_recordSerializer, EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from employees.models import Employee

from django.http import Http404
from rest_framework import mixins, generics, viewsets
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from .paginations import CustomPagination
from employees.filters import EmployeeFilter
from rest_framework.filters import SearchFilter, OrderingFilter

# Create your views here.
# function Based views

# fetching static data as jsonresponce 

# def app_nameView(request):
#     any_name = {
#         'id':1,
#         'name':'anyOne',
#         'class':'engineering',
#     }
#     return JsonResponse(any_name)
    
    
  
# fetching dynamic data 
  

# def app_nameView(request):
#     record = student_record.objects.all() 
#     record_list = list(record.values())
#     print(record)
#     return JsonResponse(record_list, safe=False) 

# instead of handling data manuly use serializer to fetch data
# decorator
@api_view(['GET', 'POST'])
def app_nameView(request):
    if request.method == 'GET':
        # get all data from student_record 
        record = student_record.objects.all()
        serializer = Student_recordSerializer(record, many =True)
        return Response(serializer.data, status=status.HTTP_200_OK )
    elif request.method == 'POST':
        serializer = Student_recordSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    
@api_view(['GET', 'PUT', 'DELETE'])   
def studentDetailView(request, pk):
    try:
        student = student_record.objects.get(pk=pk)
    except student_record.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    
    if request.method == 'GET':
        serializer =Student_recordSerializer(student)  
        return Response(serializer.data, status=status.HTTP_200_OK)  
        
    elif request.method == 'PUT':
        serializer = Student_recordSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 
           
    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)





# class Based views

# class Employees(APIView):
#     def get(self, request):
#         employees = Employee.objects.all()
#         serializer = EmployeeSerializer(employees, many = True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
        
      
      
      
#     def post(self, request):
#         serializer = EmployeeSerializer(data= request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
# # to fetch single employee data     

# class EmployeeDetail(APIView):
#     def get_object(self, pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404
           
       
       
#     def get(self, request, pk):
#         employee = self.get_object(pk) 
#         serializer = EmployeeSerializer(employee) 
#         return Response(serializer.data, status= status.HTTP_200_OK)
    
    
#     # update data 
    
#     def put(self, request, pk):
#         # return
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializer(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# # Delete an object
#     def delete(self,request, pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
    
    
# builtin django crud opration with mixins in class based views generics.GenericAPIView which will handle incoming http reponce and in which format will be reponse

# listModelMixin will fetch data 
# mixins
"""
class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset =Employee.objects.all()
    serializer_class =EmployeeSerializer
    
    def get(self, request):
        return self.list(request)
    
    def post(self, request):
        return self.create(request)
    
    
# to fetch single object primery key based operations
# mixins
class EmployeeDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset =Employee.objects.all()
    serializer_class = EmployeeSerializer
    
    def get(self, request, pk):
        return self.retrieve(request, pk)
     
    
    def put(self, request, pk):
        return self.update(request, pk)
    
    
    
    def delete(self, request, pk):
        return self.destroy(request, pk)

"""

# GenericsAPIView offers single and combination of crud operation 

# class Employees(generics.ListAPIView, generics.CreateAPIView):
# combination
"""
class Employees(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    
#  to fetch single object with primery key and permarom crud
# class EmployeeDetail(generics.RetrieveAPIView, generics.UpdateAPIView, generics.DestroyAPIView):
# combination
class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = 'pk'
    
    """
    
    
    # now we will use viewset and viewmodel for crudoperation builtin
    
"""    

class EmployeeViewset(viewsets.ViewSet):
    def list(self, request):
        queryset = Employee.objects.all()
        serializer = EmployeeSerializer(queryset, many= True)
        return Response(serializer.data)
    # to post data or create data
    def create(self, request):
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors)
    # to retrieve single object 
    
    def retrieve(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    # update 
    def update(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def delete(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        
"""

# now we will use modelviewset for crud operations and this will perform all crud operations 

class EmployeeViewset(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    pagination_class = CustomPagination
    # global filtering
    # filterset_fields = ['designation']
    filterset_class = EmployeeFilter
    
    
    
class BlogsView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    # filter_backends = [SearchFilter]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['^blog_title', 'blog_body']
    ordering_fields = ['id', 'blog_title']
    

class CommentsView(generics.ListCreateAPIView):
    queryset= Comment.objects.all()
    serializer_class = CommentSerializer
    
    
class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all() 
    serializer_class = BlogSerializer
    lookup_field = 'pk'


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = 'pk'
    