from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """Разрешить владельцу профиля редактировать его, остальным только чтение."""

    def has_object_permission(self, request, view, obj):
        # Разрешить чтение для всех
        if request.method in permissions.SAFE_METHODS:
            return True
        # Разрешить редактирование только владельцу (Profile.user)
        return hasattr(obj, 'user') and obj.user == request.user
