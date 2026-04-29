from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Category, Product, LiveEvent, Cart, CartItem


# ── Helpers ──────────────────────────────────────────────────────────────────

def _get_cart(request):
    """Get or create a session-bound Cart."""
    if not request.session.session_key:
        request.session.create()
    cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart


def _is_htmx(request):
    return request.headers.get('HX-Request') == 'true'


# ── Shop pages ────────────────────────────────────────────────────────────────

def shop_index(request):
    qs = Product.objects.filter(is_active=True).select_related('category')

    category_slug = request.GET.get('category')
    query = request.GET.get('q', '').strip()

    if category_slug:
        qs = qs.filter(category__slug=category_slug)
    if query:
        qs = qs.filter(name__icontains=query)

    context = {
        'products':     qs,
        'categories':   Category.objects.all(),
        'active_event': LiveEvent.objects.filter(is_active=True).first(),
        'cart':         _get_cart(request),
        'query':        query,
        'active_cat':   category_slug,
    }

    # HTMX request — return product grid fragment only
    if _is_htmx(request):
        return render(request, 'partials/_product_grid.html', context)
    return render(request, 'shop/index.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    return render(request, 'shop/product_detail.html', {
        'product': product,
        'cart':    _get_cart(request),
    })


def live_event(request):
    event = get_object_or_404(LiveEvent, is_active=True)
    return render(request, 'shop/live.html', {
        'event': event,
        'cart':  _get_cart(request),
    })


# ── Cart actions (HTMX-first) ─────────────────────────────────────────────────

@require_POST
def add_to_cart(request, product_id):
    product  = get_object_or_404(Product, id=product_id, is_active=True, stock__gt=0)
    cart     = _get_cart(request)
    quantity = max(1, int(request.POST.get('quantity', 1)))

    item, created = CartItem.objects.get_or_create(
        cart=cart, product=product,
        defaults={'unit_price': product.current_price, 'quantity': quantity},
    )
    if not created:
        item.quantity += quantity
        item.save(update_fields=['quantity'])

    if _is_htmx(request):
        response = render(request, 'components/_cart_badge.html', {'cart': cart})
        # Tell Alpine/HTMX to show a success toast
        response['HX-Trigger'] = f'{{"showToast": "{product.name} ditambahkan ke keranjang"}}'
        return response

    return redirect('shop:index')


@require_POST
def remove_from_cart(request, item_id):
    cart = _get_cart(request)
    CartItem.objects.filter(id=item_id, cart=cart).delete()

    if _is_htmx(request):
        return render(request, 'partials/_cart_sidebar.html', {'cart': cart})
    return redirect('shop:cart')


@require_POST
def update_qty(request, item_id):
    cart     = _get_cart(request)
    quantity = int(request.POST.get('quantity', 1))

    if quantity < 1:
        CartItem.objects.filter(id=item_id, cart=cart).delete()
    else:
        CartItem.objects.filter(id=item_id, cart=cart).update(quantity=quantity)

    if _is_htmx(request):
        return render(request, 'partials/_cart_sidebar.html', {'cart': cart})
    return redirect('shop:cart')


def cart_view(request):
    cart = _get_cart(request)
    if _is_htmx(request):
        return render(request, 'partials/_cart_sidebar.html', {'cart': cart})
    return render(request, 'shop/cart.html', {'cart': cart})
