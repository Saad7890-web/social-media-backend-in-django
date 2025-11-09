from .serializers import RegisterSerializer

def register_user(data):
    serializer = RegisterSerializer(data=data)
    if serializer.is_valid():
        user = serializer.save()
        return {"success": True, "user": user}
    return {"success": False, "errors": serializer.errors}
