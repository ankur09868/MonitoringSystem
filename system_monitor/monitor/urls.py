# monitor/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard),  # Homepage shows dashboard
    path('api/system-data/', views.receive_system_data),
    path('api/system/<int:system_id>/', views.system_detail, name='system_detail'),
    path('api/process/<int:system_id>/', views.process_tree, name='process_tree'),
]
