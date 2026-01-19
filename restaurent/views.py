from django.shortcuts import render,redirect
from .models import food, order
from django.contrib.auth import authenticate, login,logout
# Create your views here.
def home(request):
    return render(request,'home.html')
def foods(request):
    foodis=food.objects.all()
    return render(request,'foods.html',{'foodis':foodis})
def add_item(request):
    if request.method=="POST":
        item=request.POST.get('item')
        price=request.POST.get('price')
        descrioption=request.POST.get('description')

        if item and price and descrioption:
            food.objects.create(
                item=item,
                price=price,
                descrioption=descrioption,
            )
            return redirect('food')
        else:
            error="Feel All the fields"
            return render(request,'add_food.html',{'error',error})
    return render(request,'add_food.html')

def delete_item(request,item):
    foods=food.objects.get(pk=item)
    foods.delete()
    return redirect('food')

def update_item(request,item):
    foods=food.objects.get(id=item)
    if request.method == 'POST':
       foods.item=request.POST.get('item')
       foods.descrioption=request.POST.get('description')
       foods.price=request.POST.get('price')
       foods.save()
       return redirect('food')
    return render(request,'update_item.html')
def placeorder(request):
    items=food.objects.all()
    order_item=[]
    if request.method == 'POST':
        checkedid = request.POST.getlist('checked_items')
        items=food.objects.filter(id__in=checkedid)
        selected_item=" "
        price=0
        for item in items:
         selected_item+= f"{item.item}, "
         price+=item.price
         order_item.append({
             'name' : item.item,
             'price': item.price
             })
        order.objects.create(
            order_food= selected_item,
            price=price,
        )
        return render(request,'sells.html',{'items':items,'order_item':order_item})
    return render(request,'placeholder.html',{'items':items})
def sells(request):
    sells=order.objects.all()
    return render(request,'sells.html',{"sells":sells})

def login_admin(request):
    if request.method == 'POST':
     username=request.POST["username"]
     password=request.POST['password']
     user= authenticate(request,username=username,password=password)
     if user is not None:
         login(request,user)
         return redirect('home')
     else:
         redirect('login_admin')

    return render(request,'login.html')

def loggedout(request):
    logout(request)
    return redirect('home')