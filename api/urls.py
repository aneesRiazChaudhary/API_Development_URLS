from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees', views.EmployeeViewset, basename='employee')

urlpatterns = [
    path('app_name/', views.app_nameView),
    path('app_name/<int:pk>/', views.studentDetailView),
    

    # class based view
    # path('employees/', views.Employees.as_view()),
    # to fetch single data 
    # path('employees/<int:pk>/', views.EmployeeDetail.as_view()),

        
# now we will use built in routing with viewset and viewmodel
    
    path('', include(router.urls)),
    path('blogs/', views.BlogsView.as_view()),
    path('comments/', views.CommentsView.as_view()),
    
    path('blogs/<int:pk>/', views.BlogDetailView.as_view()),
    path('comments/<int:pk>/', views.CommentDetailView.as_view()),


      
]

