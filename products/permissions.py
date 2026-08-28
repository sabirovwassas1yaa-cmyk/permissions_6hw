from rest_framework.permissions import BasePermission


class IsManager(BasePermission):
    message = 'Доступ разрешён только менеджеру.'

    def has_permission(self, request, view):
        user = request.user

        return (
            user
            and user.is_authenticated
            and (user.is_superuser or user.groups.filter(name='Managers').exists())
        )