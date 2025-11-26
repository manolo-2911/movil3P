from django.urls import path, include
from . import views 
urlpatterns = [
    path("home/",views.saludo, name = "PSI 6 MANUEL"),
]


from django.contrib import admin
from django.urls import path,include

urlspatterns = [
    path('admin/', admin.site.urls),
    path("/,include ('miapp.urls')).
]