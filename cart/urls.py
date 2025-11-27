from django.urls import path
from . import views

app_name = "store"

urlpatterns = [
    path("", views.Cart, name="cart_detail"),
    path("category/<slug:category_slug>/", views.cart_detail, name="Category_list"),
    path("<slug:slug>/", views.Cart, name="cart_detail"),
]
