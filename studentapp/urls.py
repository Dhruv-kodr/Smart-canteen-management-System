from django.urls import path
from . import views
urlpatterns=[
    path('',views.index,name='dash'),
    path('menu',views.menu,name='menu'),
    path('cart/<id>',views.cart,name="cart"),
    path('buycart/<id>',views.buycart,name="buycart"),
    path('cart',views.viewcart,name="viewcart"),
    path('addcart/<id>',views.addcart,name='addcart'),
    path('subcart/<id>',views.subcart,name='subcart'),
    path('delcart/<id>',views.delcart,name='delcart'),
    path('buy/<id>',views.buy,name='buy'),
    path('order',views.order,name='order'),
    path('feedback',views.feedback,name='feedback'),
    path('viewfeedback',views.viewfeedback,name='viewfeedback'),
    path('buy',views.buyall,name='buy')
]   