from django.urls import path
from . import views

urlpatterns = [
    path('department/', views.create_department),
    path('employee/', views.create_employee),
    path('employee/salary/', views.set_base_salary),
    path('employee/leave/', views.update_leave),
    path('employee/payable/', views.calculate_salary),
    path('department/<uuid:dept_id>/high-earners/', views.high_earners_in_department),
    path('high-earners/<str:month>/<str:year>/', views.high_earners_in_month),
]
