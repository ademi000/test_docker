from rest_framework import permissions


class CheckOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.status == 'host':
            return True
        return False


class CheckGuest(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.status == 'guest':
            return True
        return False