from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('login', views.login_view, name="login"),
    path('register', views.register_view, name="register"),
    path('products', views.product_dashboard, name="product_dashboard"),  # ✅ use this
    path('logout', views.logout_view, name="logout"),
    path("edit/<int:pk>/", views.edit_product, name="edit_product"),
    path("delete/<int:pk>/", views.delete_product, name="delete_product"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
