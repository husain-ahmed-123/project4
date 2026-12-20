# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

    # path('restaurant/<int:id>/', views.restaurant_details),
    # path('restaurant/create/',views.restaurant_create),
    # path('restaurant/<int:id>/edit',views.update_restaurant),
    # path('restaurant/<int:id>/delete',views.delete_restaurant),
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
    # path('cart/create/',views.CartCreateView.as_view()),
    # path('cart/<int:id>/',views.CartListView.as_view()),
    # path('cart/<int:id>/edit',views.CartUpdateView.as_view()),
    # path('cart/<int:id>/delete',views.CartDeleteView.as_view()),
    # path('cart_item/create/',views.Cart_itemCreateView.as_view()),
    # path('cart_item/<int:id>/',views.Cart_itemListView.as_view()),
    # path('cart/<int:id>/edit',views.Cart_itemUpdateView.as_view()),
    # path('cart/<int:id>/delete',views.Cart_itemDeleteView.as_view()),
    # path('order_item/create/',views.Order_itemCreateView.as_view()),
    # path('cart_item/<int:id>/',views.Order_itemListView.as_view()),
    # path('order_item/<int:id>/edit',views.Order_itemUpdateView.as_view()),
    # path('order_item/<int:id>/delete',views.Order_itemDeleteView.as_view()),




    
   

]
