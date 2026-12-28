"""
URL configuration for SaasProject project.

"""
from django.contrib import admin
from django.urls import path, include
from auth import views as auth_views
from checkouts import views as checkout_views
from subscriptions import views as subscriptions_views    
from .views import (about_view,
                    home_view,
                    pw_protected_view,
                    user_only_view,
                    staff_only_view,
)

urlpatterns = [
    path("", home_view, name="home"),
    # path("login/", auth_views.login_view, name="login"),
    # path("register/", auth_views.register_view, name="register"),
    path("checkout/sub-price/<int:price_id>/", checkout_views.product_price_redirect_view, name='sub-price-checkout'),
    path("checkout/start/", checkout_views.checkout_redirect_view, name='stripe-checkout-start'),
    path("checkout/success/", checkout_views.checkout_finalize_view, name='stripe-checkout-end'),
    path("pricing/", subscriptions_views.subscription_price_view, name="pricing"),
    path("pricing/<str:interval>/", subscriptions_views.subscription_price_view, name="pricing_interval"),
    path("protected/", pw_protected_view, name="pw-protected"),
    path("protected/user-only/", user_only_view, name="user-only"),
    path("protected/staff-only/", staff_only_view, name="staff-only"),
    path("about/", about_view, name="about"),
    path("hello-world/", home_view, name="hello-world"),
    path("hello-world.html", home_view, name="hello-world-html"),
    path('accounts/billing/', subscriptions_views.user_subscription_view, name='user_subscription'),
    path('accounts/billing/cancel', subscriptions_views.user_subscription_cancel_view, name='user_subscription_cancel'),
    path('accounts/', include('allauth.urls')),
    path('profiles/', include('profiles.urls')),
    path("admin/", admin.site.urls),
]
