from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.usuarios_v, name="usuarios"),
    path("inicio/", views.inicio, name="inicio"),

    path("add_tarea/", views.add_tarea, name="add_tarea"),
    path("registro/", views.registro, name="registro"),

    path("editar_tarea/<int:tarea_id>/", views.editar_tarea, name="editar_tarea"),
    path("borrar_tarea/<int:tarea_id>/", views.borrar_tarea, name="borrar_tarea"),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="aplicacion/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),
]
