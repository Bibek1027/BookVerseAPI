from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrAdmin(BasePermission):
    
    def has_object_permission(self, request, view, obj):
    
        #Admin can do everything
        if request.user and request.user.is_staff:
            return True
        
        #read permission allowed for everyone by view
        if request.method in SAFE_METHODS:
            return True
        
        #Only owner can delete/modify
        return obj.user == request.user

