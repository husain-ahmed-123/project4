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
    path('product/create/',views.ProductCreateView),
    path('product/int_id/',views.ProcductListView),
    path('product/int_id/edit',views.ProductupdateView),
    path('product/int_id/delete',views.ProductDeleteView),
    path('order/create/',views.OrderCreateView),
    path('order/int_id/',views.OrderListView),
    path('order/int_id/edit',views.OrderUpdateView),
    path('order/int_id/delete',views.OrderDeleteView),
    path('cart/create/',views.CartCreateView),
    path('cart/int_id/',views.CartListView),
    path('cart/int_id/edit',views.CartUpdateView),
    path('cart/int_id/delete',views.CartDeleteView),
    path('cart_item/create/',views.Cart_itemCreateView),
    path('cart_item/int_id/',views.Cart_itemListView),
    path('cart/int_id/edit',views.Cart_itemUpdateView),
    path('cart/int_id/delete',views.Cart_itemDeleteView),
    path('order_item/create/',views.Order_itemCreateView),
    path('cart_item/int_id/',views.Order_itemListView),
    path('order_item/int_id/edit',views.Order_itemUpdateView),
    path('order_item/int_id/delete',views.Order_itemDeleteView),




    
   

]
