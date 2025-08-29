from django.contrib import admin

# Register your models here.
from gestionPedidos.models import Cliente,Pedido,Producto

# Register your models here.
class ClienteAdmin(admin.ModelAdmin):
    list_display=("nombre","apellidoP","apellidoM","email","telefono")
    search_fields=("nombre","apellidoP","apellidoM")
class ProductoAdmin(admin.ModelAdmin):
    list_display=("nombre","seccion","precio")
    search_fields=("nombre","seccion")
    list_filter=("seccion",)
class PedidoAdmin(admin.ModelAdmin):
    list_display=("numero","fecha","entregado")
    search_fields=("numero","fecha")
    list_filter=("fecha",)
    date_hierarchy="fecha"
admin.site.register(Cliente,ClienteAdmin)
admin.site.register(Pedido,PedidoAdmin)
admin.site.register(Producto,ProductoAdmin)