"""
URL configuration for first_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from name_app import views

urlpatterns = [
path("", views.index,name="index"),
path("category/<int:pk>/",views.category_details,name="category_details"),
path("browse/", views.browse,name="browse"),
path("profile/", views.profile,name="profile"),
path("streams/", views.streams, name="streams"),
path("streams/add/", views.game_create, name="game_create"),
path("streams/<int:pk>/edit/", views.game_update, name="game_update"),
path("streams/<int:pk>/delete/", views.game_delete, name="game_delete"),
path("details/", views.details,name="details"),
path("admin/", admin.site.urls),
]
