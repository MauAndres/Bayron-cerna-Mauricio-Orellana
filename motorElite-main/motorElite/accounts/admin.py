from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from vehicles.models import Vehicle
from .forms import UserRegistrationForm

# Desregistrar el UserAdmin por defecto
admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = UserRegistrationForm
    
    # Campos a mostrar en el formulario de creación (add_form)
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'first_name', 'last_name', 'user_type', 'password1', 'password2'),
        }),
    )

    def save_model(self, request, obj, form, change):
        # Guardar el usuario primero
        super().save_model(request, obj, form, change)
        
        # Si es una creación (no edición) y el formulario tiene user_type
        if not change and 'user_type' in form.cleaned_data:
            user_type = form.cleaned_data.get('user_type')
            
            # Lógica de Grupos
            group, created = Group.objects.get_or_create(name=user_type.capitalize())
            
            if created:
                # Asignar permisos al nuevo grupo
                vehicle_ct = ContentType.objects.get_for_model(Vehicle)
                user_ct = ContentType.objects.get_for_model(User)
                
                permissions = []
                
                if user_type == 'vendedor':
                    # Vendedor: Ver y Agregar Vehículos
                    permissions.extend(Permission.objects.filter(
                        content_type=vehicle_ct,
                        codename__in=['view_vehicle', 'add_vehicle']
                    ))
                elif user_type == 'gerente':
                    # Gerente: CRUD Vehículos + CRUD Usuarios (para crear vendedores)
                    permissions.extend(Permission.objects.filter(
                        content_type=vehicle_ct,
                        codename__in=['view_vehicle', 'add_vehicle', 'change_vehicle', 'delete_vehicle']
                    ))
                    # Permisos para gestionar usuarios
                    permissions.extend(Permission.objects.filter(
                        content_type=user_ct,
                        codename__in=['add_user', 'change_user', 'view_user', 'delete_user']
                    ))
                
                group.permissions.set(permissions)
            
            # Asignar usuario al grupo
            obj.groups.add(group)
            
            # Dar acceso al admin (is_staff)
            obj.is_staff = True
            obj.save()
