from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", home, name="home"),
    path("shop/", shop, name="shop"),
    path("products/<int:pk>/", detail, name="detail"),
    path("likes/", likes, name="likes"),
    path("cart/", cart, name="cart"),
    path("cart/<int:pk>/", cart_add, name="cart_add"),
    path("cart_update/<int:pk>/", cart_update, name="cart_update"),
    path("cart_del/<int:pk>/", cart_del, name="cart_del"),
    path("user_like/<int:pk>/", user_liked, name="user_like"),
    path("register/", register, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("user_profile/", user_profile, name="user_profile"),
    path("contact/", contact, name="contact"),
    path('comments/<int:pk>/', detail_comment, name="detail_comment"),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)