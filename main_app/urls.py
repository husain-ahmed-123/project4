# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),
    path('products/',views.ProcductListView.as_view()),
    path('products/', views.ProcductListView.as_view(), name='product_list'),
    path('products/create/', views.ProductCreateView.as_view(), name='product_create'),
    path('products/<int:id>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('products/<int:id>/edit/', views.ProductupdateView.as_view(), name='product_edit'),
    path('products/<int:id>/delete/', views.ProductDeleteView.as_view(), name='product_delete'),
    path('order/', views.OrderListView.as_view(), name='order_list'),
    path('order/create/', views.OrderCreateView.as_view(), name='order_create'),
    path('order/<int:order_id>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('order/<int:order_id>/update/', views.OrderUpdateView.as_view(), name='order_update'),
    path('order/<int:order_id>/delete/', views.OrderDeleteView.as_view(), name='order_delete'),
    path('cart/', views.CartListView.as_view(), name='cart_list'),
    path('cart/create/', views.CartCreateView.as_view(), name='cart_create'),
    path('cart/<int:cart_id>/', views.CartDetailView.as_view(), name='cart_detail'),
    path('cart/<int:cart_id>/update/', views.CartUpdateView.as_view(), name='cart_update'),
    path('cart/<int:cart_id>/delete/', views.CartDeleteView.as_view(), name='cart_delete'),
    path('cart_item/', views.CartItemListView.as_view(), name='cart_item_list'),
    path('cart_item/create/', views.CartItemCreateView.as_view(), name='cart_item_create'),
    path('cart_item/<int:cart_item_id>/update/', views.CartItemUpdateView.as_view(), name='cart_item_update'),
    path('cart_item/<int:cart_item_id>/delete/', views.CartItemDeleteView.as_view(), name='cart_item_delete'),
    path('order_item/', views.OrderItemListView.as_view(), name='order_item_list'),
    path('order_item/create/', views.OrderItemCreateView.as_view(), name='order_item_create'),
    path('order_item/<int:order_item_id>/update/', views.OrderItemUpdateView.as_view(), name='order_item_update'),
    path('order_item/<int:order_item_id>/delete/', views.OrderItemDeleteView.as_view(), name='order_item_delete'),
    path('products/<int:id>/add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),
    path('products/<int:id>/add-to-cart/', views.AddToCartView.as_view(), name='add_to_cart'),

   

]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)