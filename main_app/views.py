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


from django.views.generic import CreateView,UpdateView,DeleteView,ListView
# product CRUD
class ProductCreateView(CreateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = '/product'

class ProductupdateView(UpdateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = '/product/'
    pk_url_kwarg = 'product_id'

class ProcductListView(ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'

    # queryset = Product.objects.filter(in_print = True)
    # def get_context_data(self, **kwargs):
    #     ctx = super().get_context_data(**kwargs)
    #     ctx['name'] = 'Zaid'
    #     return ctx

class ProductDeleteView(DeleteView):
    model = Product
    success_url = '/product/'
    pk_url_kwarg = 'product_id'
# order CRUD
class OrderCreateView(CreateView):
    model = Order
    template_name = 'order_form.html'
    form_class = OrderForm
    success_url = '/order'

class OrderUpdateView(UpdateView):
    model = Product
    template_name = 'order_form.html'
    form_class = OrderForm
    success_url = '/order/'
    pk_url_kwarg = 'order_id'

class OrderListView(ListView):
    model = Order
    template_name = 'order_form.html'
    context_object_name = 'order'
    # queryset = Order.objects.filter(in_print = True)

class OrderDeleteView(DeleteView):
    model = Order
    success_url = '/order/'
    pk_url_kwarg = 'order_id'

# cart CRUD
class CartCreateView(CreateView):
    model = Cart
    template_name = 'cart_form.html'
    form_class = CartForm
    success_url = '/cart'

class CartUpdateView(UpdateView):
    model = Cart
    template_name = 'cart_form.html'
    form_class = CartForm
    success_url = '/cart/'
    pk_url_kwarg = 'cart_id'

class CartListView(ListView):
    model = Cart
    template_name = 'cart_form.html'
    context_object_name = 'cart'
    # queryset = Cart.objects.filter(in_print = True)

class CartDeleteView(DeleteView):
    model = Cart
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
    # queryset = Cart_item.objects.filter(in_print = True)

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
    # queryset = Cart_item.objects.filter(in_print = True)

class Order_itemDeleteView(DeleteView):
    model = Cart_itemFrom
    success_url = '/order_item/'
    pk_url_kwarg = 'order_item_id'
