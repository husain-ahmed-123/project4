from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import OrderItem, CartItem, Cart, Order, Product
from .forms import ProductForm,OrderForm,CartForm,CartItemForm,OrderItemForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


def homepage(request):
    return render(request,'homepage.html')

@login_required
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))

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
class AddToCartView(LoginRequiredMixin, View):
    def post(self, request, id):
        product = get_object_or_404(Product, id=id)
        cart, _ = Cart.objects.get_or_create(user=request.user)
        quantity = int(request.POST.get('quantity', 1))

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity},
        )
        if not created:
            item.quantity += quantity
            item.save()

        return redirect('cart_detail', cart_id=cart.id)

from django.views.generic import CreateView,UpdateView,DeleteView,ListView,DetailView 
class ProductCreateView(CreateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = '/products'

class ProductupdateView(UpdateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = '/products/'
    pk_url_kwarg = 'id'

class ProcductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_details.html'
    context_object_name = 'product'
    pk_url_kwarg = 'id'

class ProductDeleteView(DeleteView):
    model = Product
    success_url = '/products/'
    pk_url_kwarg = 'id'
# order CRUD
class OrderCreateView(CreateView):
    model = Order
    template_name = 'order_form.html'
    form_class = OrderForm
    success_url = '/order/'


class OrderUpdateView(UpdateView):
    model = Order
    template_name = 'order_form.html'
    form_class = OrderForm
    success_url = '/order/'
    pk_url_kwarg = 'order_id'


class OrderListView(ListView):
    model = Order
    template_name = 'order_list.html'
    context_object_name = 'orders'


class OrderDetailView(DetailView):
    model = Order
    template_name = 'order_details.html'
    context_object_name = 'order'
    pk_url_kwarg = 'order_id'


class OrderDeleteView(DeleteView):
    model = Order
    success_url = '/order/'
    template_name = 'order_confirm_delete.html' 
    pk_url_kwarg = 'order_id'

# cart CRUD
class CartCreateView(CreateView):
    model = Cart
    template_name = 'cart_form.html'
    form_class = CartForm
    success_url = '/cart/'


class CartUpdateView(UpdateView):
    model = Cart
    template_name = 'cart_form.html'
    form_class = CartForm
    success_url = '/cart/'
    pk_url_kwarg = 'cart_id'


class CartListView(ListView):
    model = Cart
    template_name = 'cart_list.html'
    context_object_name = 'carts'


class CartDetailView(DetailView):
    model = Cart
    template_name = 'cart_details.html'
    context_object_name = 'cart'
    pk_url_kwarg = 'cart_id'


class CartDeleteView(DeleteView):
    model = Cart
    template_name = 'cart_confirm_delete.html'
    success_url = '/cart/'
    pk_url_kwarg = 'cart_id'

# cart_item CRUD 
class CartItemCreateView(CreateView):
    model = CartItem
    template_name = 'cart_item_form.html'
    form_class = CartItemForm
    success_url = '/cart_item/'


class CartItemUpdateView(UpdateView):
    model = CartItem
    template_name = 'cart_item_form.html'
    form_class = CartItemForm
    success_url = '/cart_item/'
    pk_url_kwarg = 'cart_item_id'


class CartItemListView(ListView):
    model = CartItem
    template_name = 'cart_item_list.html'
    context_object_name = 'cart_items'


class CartItemDeleteView(DeleteView):
    model = CartItem
    template_name = 'cart_item_confirm_delete.html'
    success_url = '/cart_item/'
    pk_url_kwarg = 'cart_item_id'

# Order_item CRUD
class OrderItemCreateView(CreateView):
    model = OrderItem
    template_name = 'order_item_form.html'
    form_class = OrderItemForm
    success_url = '/order_item/'


class OrderItemUpdateView(UpdateView):
    model = OrderItem
    template_name = 'order_item_form.html'
    form_class = OrderItemForm
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'


class OrderItemListView(ListView):
    model = OrderItem
    template_name = 'order_item_list.html'
    context_object_name = 'order_items'


class OrderItemDeleteView(DeleteView):
    model = OrderItem
    template_name = 'order_item_confirm_delete.html'
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'
