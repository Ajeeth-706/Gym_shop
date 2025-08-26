# from django.contrib.auth import logout
# from django.http import HttpResponse
# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib import messages
# from django.contrib.auth.hashers import make_password, check_password
# from .models import UserProfile, Product, Category
# from .forms import ProductForm
#
#
# def register_view(request):
#     if request.method == 'POST':
#         name = request.POST['name']
#         gender = request.POST['Gender']
#         phone = request.POST['phone']
#         email = request.POST['email']
#         username = request.POST['username']
#         password = make_password(request.POST['password'])
#
#         if UserProfile.objects.filter(username=username).exists():
#             messages.error(request, 'Username already exists.')
#             return redirect('register')
#
#         UserProfile.objects.create(
#             name=name,
#             gender=gender,
#             phone=phone,
#             email=email,
#             username=username,
#             password=password
#         )
#         # messages.success(request, 'Account created successfully. Please login.')
#         # return redirect('login')
#
#         return HttpResponse("""
#                     <script>
#                         alert("Account created successfully. Please login.");
#                         window.location.href = '/login';
#                     </script>
#                 """)
#
#     return render(request, 'account/register.html')
#
#
# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#
#         try:
#             user = UserProfile.objects.get(username=username)
#             if check_password(password, user.password):
#                 request.session['user_id'] = user.id
#                 messages.success(request, f'Welcome {user.name}!')
#                 return redirect('products_index')
#             else:
#                 messages.error(request, 'Invalid password.')
#         except UserProfile.DoesNotExist:
#             messages.error(request, 'User not found. Create a Account')
#
#     return render(request, 'account/login.html')
#
# def logout_view(request):
#     logout(request)  # destroys session
#     return redirect('login')  # redirect to your login page name
#
# def products_index(request):
#     categorys = Category.objects.all()
#     if not request.session.get('user_id'):
#         return redirect('login')
#
#     user = UserProfile.objects.get(id=request.session['user_id'])
#     return render(request, 'product/index.html', {
#         "user": user,
#         "categories": categorys,
#
#     })
#
# def product_dashboard(request):
#     products = Product.objects.all()
#     categories = Category.objects.all()
#
#     if request.method == "POST":
#         form = ProductForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Product saved successfully!")
#             return redirect("product_dashboard")
#         else:
#             print("❌ FORM ERRORS:", form.errors)
#             messages.error(request, "Error: Please check the form fields.")
#     else:
#         form = ProductForm()
#
#     return render(request, "product/index.html", {
#         "form": form,
#         "products": products,
#         "categories": categories
#     })
#
#
#
# def edit_product(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     if request.method == "POST":
#         form = ProductForm(request.POST, request.FILES, instance=product)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Product updated successfully!")
#             return redirect("product_dashboard")
#     else:
#         form = ProductForm(instance=product)
#
#     return render(request, "edit_product.html", {"form": form})
#
#
# def delete_product(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     product.delete()
#     messages.success(request, "Product deleted successfully!")
#     return redirect("product_dashboard")

from django.contrib.auth import logout
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import UserProfile, Product, Category
from .forms import ProductForm

def register_view(request):
    if request.method == 'POST':
        name = request.POST['name']
        gender = request.POST['Gender']
        phone = request.POST['phone']
        email = request.POST['email']
        username = request.POST['username']
        password = make_password(request.POST['password'])

        if UserProfile.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        UserProfile.objects.create(
            name=name,
            gender=gender,
            phone=phone,
            email=email,
            username=username,
            password=password
        )

        return HttpResponse("""
            <script>
                alert("Account created successfully. Please login.");
                window.location.href = '/login';
            </script>
        """)

    return render(request, 'account/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = UserProfile.objects.get(username=username)
            if check_password(password, user.password):
                request.session['user_id'] = user.id
                messages.success(request, f'Welcome {user.name}!')
                return redirect('product_dashboard')
            else:
                messages.error(request, 'Invalid password.')
        except UserProfile.DoesNotExist:
            messages.error(request, 'User not found. Create an account.')

    return render(request, 'account/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def product_dashboard(request):
    if not request.session.get('user_id'):
        return redirect('login')

    user = UserProfile.objects.get(id=request.session['user_id'])
    products = Product.objects.all()
    categories = Category.objects.all()

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Product saved successfully!")
            return redirect("product_dashboard")
        else:
            print("❌ FORM ERRORS:", form.errors)
            messages.error(request, "Error: Please check the form fields.")
    else:
        form = ProductForm()

    return render(request, "product/index.html", {
        "user": user,
        "form": form,
        "products": products,
        "categories": categories
    })


def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect("product_dashboard")
    else:
        form = ProductForm(instance=product)

    return render(request, "edit_product.html", {"form": form})


def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.success(request, "Product deleted successfully!")
    return redirect("product_dashboard")

