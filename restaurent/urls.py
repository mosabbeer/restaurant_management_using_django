
from django.urls import path
from .import views

urlpatterns = [
    path('',views.home, name='home' ),
    path('foods/',views.foods, name='food' ),
    path('add_item/',views.add_item, name='add_item' ),
    path('item/<int:item>/',views.delete_item,name='delete_item'),
    path('update/<int:item>',views.update_item,name='update_item'),
    path('placeorder/',views.placeorder,name='placeorder'),
    path('sells/',views.sells,name='sells'),
    path('login/',views.login_admin,name='login_admin'),
    path('loggedout',views.loggedout,name='loggedout'),
]