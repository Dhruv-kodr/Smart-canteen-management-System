from django.urls import path
from . import views


urlpatterns=[
    path('',views.index,name='dash'),
    path('view',views.view,name="view"),
    path('edit/<id>',views.edit,name="edit"),
    path('delete/<id>',views.delete,name="delete"),
    path('addproduct',views.addproduct,name="addproduct"),
    path('viewproduct',views.viewproduct,name="viewproduct"),
    path('editpro/<id>',views.editpro,name='editpro'),
    path('deletepro/<id>',views.deletepro,name='deletepro'),
    path('penorder',views.penorder,name='penorder'),
    path('proorder',views.proorder,name='proorder'),
    path('prorder/<id>',views.prorder,name='prorder'),
    path('deorder/<id>',views.deorder,name='deorder'),
    path('cnorder/<id>',views.cnorder,name='cnorder'),
    path('canorder',views.canorder,name='canorder'),
    path('deliverorder',views.deliverorder,name='deliverorder'),
    
]   
