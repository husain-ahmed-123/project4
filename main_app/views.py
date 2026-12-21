from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import Order_item,Cart_item,Cart,Order,Product
from .forms import ProductForm,OrderForm,CartForm,Cart_itemFrom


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
class Cart_itemCreateView(CreateView):
    model = Cart_item
    template_name = 'cart_item_form.html'
    form_class = Cart_itemFrom
    success_url = '/cart_item'

class Cart_itemUpdateView(UpdateView):
    model = Cart_item
    template_name = 'cart_item_form.html'
    form_class = Cart_itemFrom
    success_url = '/cart_item/'
    pk_url_kwarg = 'cart_item_id'

class Cart_itemListView(ListView):
    model = Cart_item
    template_name = 'cart_item_form.html'
    context_object_name = 'cart_item'
    

class Cart_itemDeleteView(DeleteView):
    model = Cart_item
    success_url = '/cart_item/'
    pk_url_kwarg = 'cart_item_id'

# Order_item CRUD
class Order_itemCreateView(CreateView):
    model = Order_item
    template_name = 'cart_item_form.html'
    form_class = Cart_itemFrom
    success_url = '/order_item'

class Order_itemUpdateView(UpdateView):
    model = Order_item
    template_name = 'cart_item_form.html'
    form_class = Cart_itemFrom
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'

class Order_itemListView(ListView):
    model = Order_item
    template_name = 'cart_item_form.html'
    context_object_name = 'order_item'
    

class Order_itemDeleteView(DeleteView):
    model = Cart_itemFrom
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'
