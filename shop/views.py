from django.shortcuts import get_object_or_404, render, redirect
from shop.forms import SignUpForm, SignInForm
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout
from .models import Category, Product, Contact, Like, Basket, User, Comment
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q

# Create your views here.

def home(request):
    categories = Category.objects.all()
    products = Product.objects.all().order_by('category__title')
    best_sellers = Product.objects.filter(is_best_seller=True)
    fruit_category = Category.objects.get(title="Fruits")
    veg_category = Category.objects.get(title="Vegetables")
    bread_category = Category.objects.get(title="Bread")
    meat_category = Category.objects.get(title="Meat")
    vegetables = Product.objects.filter(category=veg_category)
    fruits = Product.objects.filter(category=fruit_category)
    breads = Product.objects.filter(category=bread_category)
    meats = Product.objects.filter(category=meat_category)
    
    context = {
        "products":products,
        "categories":categories,
        "best_sellers":best_sellers,
        "vegetables":vegetables,
        "fruits":fruits,
        "breads":breads,
        "meats":meats
    }
    return render(request, "shop/index.html", context)

def shop(request):
    products = Product.objects.all()
    if request.GET.get('all') == '1':
        featured_products = Product.objects.filter(sale_price__isnull=False)
    else:
        featured_products = Product.objects.filter(sale_price__isnull=False)[:3]
    if request.GET.get("is_organic"):
        products = products.filter(is_organic=True)
    if request.GET.get("is_fresh"):
        products = products.filter(is_fresh=True)
    if request.GET.get("is_on_sale"):
        products = products.filter(is_on_sale=True)
    if request.GET.get("is_discounted"):
        products = products.filter(is_discounted=True)
    if request.GET.get("is_expired"):
        products = products.filter(is_expired=True)
        
    keyword = request.GET.get("keyword")
    if keyword:
        products = products.filter(
            Q(name__icontains=keyword) | Q(category__title__icontains=keyword) | Q(description__icontains=keyword)
        )
    
    max_price = request.GET.get("max_price")
    if max_price:
        products = products.filter(price__lte=max_price)
        
    sort_field = request.GET.get("sort")
    if sort_field:
        products = products.order_by(sort_field)
    paginator = Paginator(products, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        "page_obj":page_obj,
        "featured_products":featured_products
        
    }
    return render(request, "shop/shop_filter.html", context)

def detail(request, pk):
    product = Product.objects.get(pk=pk)
    products = Product.objects.all()
    comments = Comment.objects.filter(detail_page=product).order_by('-created_at')
    data = []
    i = 0
    while i < 5:
        from random import randint
        num = randint(0, len(products)-1)
        if not products[num] in data:
            data.append(products[num])
            i += 1
    context = {
        "products":data,
        "product":product,
        "comments":comments
    }
    return render(request, "shop/detail.html", context)

def detail_comment(request, pk):
    if request.method == "POST":
        product = get_object_or_404(Product, pk=pk)
        review = request.POST.get("review")
        if review:
            Comment.objects.create(
                detail_page=product,
                user=request.user,
                review=review
            )
    return redirect("detail", pk=pk)

def likes(request):
    likes = Like.objects.filter(user=request.user)
    products = [like.product for like in likes]
    context = {
        "products":products
    }
    
    return render(request, "shop/likes.html", context)

def user_liked(request, pk):
    product = Product.objects.get(pk=pk)
    user = request.user if request.user.is_authenticated else None
    if user:
        user_products = Like.objects.filter(user=user)
        if product in [like.product for like in user_products]:
            like_product = Like.objects.filter(user=user, product=product)
            like_product.delete()
        else:
            Like.objects.create(user=user, product=product)
    next_page = request.META.get("HTTP_REFERER","home")
    return redirect(next_page)

def cart(request):
    user_country = request.user.country
    products = Basket.objects.filter(user=request.user)
    total_price = sum([item.get_total_price() for item in products])
    total_sale = sum([item.get_total_sale() for item in products])
    total_quantity = sum([item.quantity for item in products])
    context = {
        "products":products,
        "total_price":total_price,
        "total_sale":total_sale,
        "overall_total":total_sale + 5,
        "total_quantity":total_quantity,
        "user_country":user_country
    }
    return render(request, "shop/cart.html", context)        

def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart_product, created = Basket.objects.get_or_create(product=product, user=request.user)
    if not created:
        cart_product.quantity += 1
        cart_product.save()

    next_page = request.META.get("HTTP_REFERER", "home")
    return redirect(next_page)

def cart_update(request, pk):
    product = Basket.objects.get(pk=pk)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "+":
            product.quantity += 1
        elif action == "-":
            if product.quantity > 1:
                product.quantity -= 1
            else:
                product.delete()
                return redirect("cart")
        product.save()
    return redirect("cart")

def cart_del(request, pk):
    product = get_object_or_404(Basket, pk=pk)
    product.delete()
    return redirect("cart")

def register(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignUpForm()
    context = {
        "form":form
    }

    return render(request, 'shop/components/register.html', context)

def login_view(request):
    form = SignInForm(data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect("home")
    context = {
        "form":form
    }
    return render(request, "shop/components/login.html", context)

def logout_view(request):
    logout(request)
    return redirect("login")

def user_profile(request):
    return render(request, "shop/components/user_profile.html")

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        Contact.objects.create(name=name,email=email,message=message)
    return render(request, "shop/contact.html")


