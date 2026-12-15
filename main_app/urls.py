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
    path('product/create/',views.ProductCreateView.as_view()),
    path('product/int_id/',views.ProcductListView.as_view()),
    path('product/int_id/edit',views.ProductupdateView.as_view()),
    path('product/int_id/delete',views.ProductDeleteView.as_view()),
    path('order/create/',views.OrderCreateView.as_view()),
    path('order/int_id/',views.OrderListView.as_view()),
    path('order/int_id/edit',views.OrderUpdateView.as_view()),
    path('order/int_id/delete',views.OrderDeleteView.as_view()),
    path('cart/create/',views.CartCreateView.as_view()),
    path('cart/int_id/',views.CartListView.as_view()),
    path('cart/int_id/edit',views.CartUpdateView.as_view()),
    path('cart/int_id/delete',views.CartDeleteView.as_view()),
    path('cart_item/create/',views.Cart_itemCreateView.as_view()),
    path('cart_item/int_id/',views.Cart_itemListView.as_view()),
    path('cart/int_id/edit',views.Cart_itemUpdateView.as_view()),
    path('cart/int_id/delete',views.Cart_itemDeleteView.as_view()),
    path('order_item/create/',views.Order_itemCreateView.as_view()),
    path('cart_item/int_id/',views.Order_itemListView.as_view()),
    path('order_item/int_id/edit',views.Order_itemUpdateView.as_view()),
    path('order_item/int_id/delete',views.Order_itemDeleteView.as_view()),




    
   

]
