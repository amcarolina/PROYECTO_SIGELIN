from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('landing/', views.landing, name='landing'),
    path('support/', views.support_view, name='support'),
    path('reportes/', views.reportes, name='reportes'),

    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),


    path('perfil/', views.perfil_view, name='perfil'),
    path('perfil/toggle/', views.toggle_preference, name='toggle_preference'),
    path('perfil/eliminar/', views.eliminar_cuenta, name='eliminar_cuenta'),


    path('mi-cuenta/', views.perfil_view, name='mi_cuenta'),


    path('equipos/', views.equipos_list, name='equipos_list'),
    path('equipos/nuevo/', views.equipos_form, name='equipos_form'),
    path('equipos/<int:id>/', views.equipos_detail, name='equipos_detail'),
    path('equipos/<int:id>/editar/', views.equipos_edit, name='equipos_edit'),
    path('equipos/<int:id>/eliminar/', views.equipos_delete, name='equipos_delete'),


    path('tickets/', views.tickets_list, name='tickets_list'),
    path('tickets/nuevo/', views.ticket_form, name='ticket_form'),
    path('tickets/<int:id>/', views.ticket_detail, name='ticket_detail'),
    path('tickets/<int:id>/editar/', views.ticket_edit, name='ticket_edit'),
    path('tickets/<int:id>/eliminar/', views.ticket_delete, name='ticket_delete'),


    path('stock/', views.stock_list, name='stock_list'),
    path('stock/nuevo/', views.stock_form, name='stock_form'),
    path('stock/<int:id>/editar/', views.stock_form, name='stock_edit'),
    path('stock/<int:id>/eliminar/', views.stock_delete, name='stock_delete'),

    path('perfil/toggle/', views.toggle_preference, name='toggle_preference'),
    path('perfil/eliminar/', views.eliminar_cuenta, name='eliminar_cuenta'),

]
