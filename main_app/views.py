from django.db import transaction
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import (
    TemplateView, CreateView, UpdateView, DeleteView, ListView, DetailView,
)
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Product, Order, OrderItem, Cart, CartItem
from .forms import ProductForm, OrderForm, CartForm, CartItemForm, OrderItemForm


# ---------- Mixins ----------
class OwnerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Only business owners (is_staff) can use the view."""
    def test_func(self):
        return self.request.user.is_staff


class OwnRecordsMixin:
    """Customers only see their own records. Owners see everything."""
    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(user=self.request.user)


# ---------- Home and signup ----------
class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_products'] = Product.objects.order_by('-id')[:4]
        return context


class SignupView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = '/login/'


# ---------- Product CRUD (public browsing, owner-only changes) ----------
class ProductCreateView(OwnerRequiredMixin, CreateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = '/products/'


class ProductUpdateView(OwnerRequiredMixin, UpdateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = '/products/'
    pk_url_kwarg = 'id'


class ProductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'


class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_details.html'
    context_object_name = 'product'
    pk_url_kwarg = 'id'


class ProductDeleteView(OwnerRequiredMixin, DeleteView):
    model = Product
    template_name = 'product_confirm_delete.html'
    success_url = '/products/'
    pk_url_kwarg = 'id'


# ---------- Add to cart and checkout (customers) ----------
class AddToCartView(LoginRequiredMixin, View):
    def post(self, request, id):
        product = get_object_or_404(Product, id=id)
        cart, _ = Cart.objects.get_or_create(user=request.user)
        quantity = max(1, int(request.POST.get('quantity', 1)))

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity},
        )
        if not created:
            item.quantity += quantity
            item.save()

        return redirect('cart_detail', cart_id=cart.id)


class CheckoutView(LoginRequiredMixin, TemplateView):
    template_name = 'checkout.html'

    def get_cart(self):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart

    def get(self, request, *args, **kwargs):
        cart = self.get_cart()
        if not cart.items.exists():
            return redirect('cart_detail', cart_id=cart.id)
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart = self.get_cart()
        context['cart'] = cart
        context['items'] = cart.items.select_related('product')
        return context

    def post(self, request, *args, **kwargs):
        cart = self.get_cart()
        items = cart.items.select_related('product')

        if not items.exists():
            return redirect('cart_detail', cart_id=cart.id)

        # make sure everything is still in stock
        for item in items:
            if item.quantity > item.product.stock:
                error = f"Not enough stock for {item.product.name} (only {item.product.stock} left)."
                return self.render_to_response(self.get_context_data(error=error))

        with transaction.atomic():
            order = Order.objects.create(user=request.user, total_price=cart.total)
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    unit_price=item.product.price,
                )
                item.product.stock -= item.quantity
                item.product.save()
            cart.items.all().delete()

        return redirect('order_detail', order_id=order.id)


# ---------- Order CRUD (customers see their own, owners manage all) ----------
class OrderCreateView(OwnerRequiredMixin, CreateView):
    model = Order
    template_name = 'order_form.html'
    form_class = OrderForm
    success_url = '/order/'


class OrderUpdateView(OwnerRequiredMixin, UpdateView):
    model = Order
    template_name = 'order_form.html'
    form_class = OrderForm
    success_url = '/order/'
    pk_url_kwarg = 'order_id'


class OrderListView(LoginRequiredMixin, OwnRecordsMixin, ListView):
    model = Order
    template_name = 'order_list.html'
    context_object_name = 'orders'


class OrderDetailView(LoginRequiredMixin, OwnRecordsMixin, DetailView):
    model = Order
    template_name = 'order_details.html'
    context_object_name = 'order'
    pk_url_kwarg = 'order_id'


class OrderDeleteView(OwnerRequiredMixin, DeleteView):
    model = Order
    template_name = 'order_confirm_delete.html'
    success_url = '/order/'
    pk_url_kwarg = 'order_id'


# ---------- Cart CRUD (customers see their own, owners manage all) ----------
class CartCreateView(OwnerRequiredMixin, CreateView):
    model = Cart
    template_name = 'cart_form.html'
    form_class = CartForm
    success_url = '/cart/'


class CartUpdateView(OwnerRequiredMixin, UpdateView):
    model = Cart
    template_name = 'cart_form.html'
    form_class = CartForm
    success_url = '/cart/'
    pk_url_kwarg = 'cart_id'


class CartListView(LoginRequiredMixin, OwnRecordsMixin, ListView):
    model = Cart
    template_name = 'cart_list.html'
    context_object_name = 'carts'


class CartDetailView(LoginRequiredMixin, OwnRecordsMixin, DetailView):
    model = Cart
    template_name = 'cart_details.html'
    context_object_name = 'cart'
    pk_url_kwarg = 'cart_id'


class CartDeleteView(OwnerRequiredMixin, DeleteView):
    model = Cart
    template_name = 'cart_confirm_delete.html'
    success_url = '/cart/'
    pk_url_kwarg = 'cart_id'


# ---------- CartItem CRUD (owner only) ----------
class CartItemCreateView(OwnerRequiredMixin, CreateView):
    model = CartItem
    template_name = 'cart_item_form.html'
    form_class = CartItemForm
    success_url = '/cart_item/'


class CartItemUpdateView(OwnerRequiredMixin, UpdateView):
    model = CartItem
    template_name = 'cart_item_form.html'
    form_class = CartItemForm
    success_url = '/cart_item/'
    pk_url_kwarg = 'cart_item_id'


class CartItemListView(OwnerRequiredMixin, ListView):
    model = CartItem
    template_name = 'cart_item_list.html'
    context_object_name = 'cart_items'


class CartItemDeleteView(OwnerRequiredMixin, DeleteView):
    model = CartItem
    template_name = 'cart_item_confirm_delete.html'
    success_url = '/cart_item/'
    pk_url_kwarg = 'cart_item_id'


# ---------- OrderItem CRUD (owner only) ----------
class OrderItemCreateView(OwnerRequiredMixin, CreateView):
    model = OrderItem
    template_name = 'order_item_form.html'
    form_class = OrderItemForm
    success_url = '/order_item/'


class OrderItemUpdateView(OwnerRequiredMixin, UpdateView):
    model = OrderItem
    template_name = 'order_item_form.html'
    form_class = OrderItemForm
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'


class OrderItemListView(OwnerRequiredMixin, ListView):
    model = OrderItem
    template_name = 'order_item_list.html'
    context_object_name = 'order_items'


class OrderItemDeleteView(OwnerRequiredMixin, DeleteView):
    model = OrderItem
    template_name = 'order_item_confirm_delete.html'
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'