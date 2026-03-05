from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import GroceryList, GroceryItem

def home(request):
    """Show all grocery lists (household sharing)"""
    if not request.user.is_authenticated:
        return render(request, 'lists/home.html')
    
    # SHARED LISTS - everyone sees everything
    lists = GroceryList.objects.all()  # Changed from filter()
    context = {'lists': lists}
    return render(request, 'lists/home.html', context)


@login_required
def add_item(request, list_id):
    """Add grocery item to specific list"""
    grocery_list = get_object_or_404(GroceryList, id=list_id)
    
    if request.method == 'POST':
        GroceryItem.objects.create(
            grocery_list=grocery_list,
            name=request.POST['name'],
            quantity=request.POST.get('quantity', ''),
            added_by=request.user
        )
        return redirect('list_detail', list_id=list_id)
    
    context = {'grocery_list': grocery_list}
    return render(request, 'lists/add_item.html', context)

@login_required
def list_detail(request, list_id):
    """Show single grocery list + items"""
    grocery_list = get_object_or_404(GroceryList, id=list_id)
    items = grocery_list.items.all()
    context = {'grocery_list': grocery_list, 'items': items}
    return render(request, 'lists/list_detail.html', context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'lists/register.html', {'form': form})
