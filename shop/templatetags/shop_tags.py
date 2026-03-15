from django import template
from shop.models import Category, Product, Like, Basket

register = template.Library()

@register.simple_tag()
def get_categories():
    return Category.objects.all()


@register.simple_tag()
def get_products():
    return Product.objects.all()

@register.simple_tag()
def get_likes(user):
    if user.is_authenticated:
        likes = Like.objects.filter(user=user)
        return [like.product for like in likes]
    return []


@register.simple_tag()
def get_like_count(request):
    if request.user.is_authenticated:
        return {
            "product_count": Like.objects.filter(user=request.user).count()
        }
    return {"product_count": 0}

@register.simple_tag()
def get_cart(user):
    if user.is_authenticated:
        cart = Basket.objects.filter(user=user)
        return [c.product for c in cart]
    return []

@register.simple_tag()
def get_cart_count(request):
    if request.user.is_authenticated:
        return {
            "product_count": Basket.objects.filter(user=request.user).count()
        }
    return {"product_count":0}
    