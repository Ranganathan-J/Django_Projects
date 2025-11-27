from django.urls import path
from . import views

app_name = "store"

urlpatterns = [
    path("", views.Order, name="order_detail"),
    path("category/<slug:category_slug>/", views.order_create, name="product_list_by_category"),
    path("<slug:slug>/", views.OrderItem, name="order"),
]
