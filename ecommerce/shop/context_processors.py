from shop.models import Category
from cart.models import Cart

def links(request):

    c=Category.objects.all()


    cart_count=0

    if request.user.is_authenticated:

        cart_items = Cart.objects.filter(user=request.user)
        cart_count = sum(item.quantity for item in cart_items)


    return{'links':c,'cart_count': cart_count}