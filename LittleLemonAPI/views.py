from rest_framework import generics, status, permissions
from rest_framework.response import Response
from django.contrib.auth.models import User, Group
from django.shortcuts import get_object_or_404
from .models import Category, MenuItem, Cart, Order, OrderItem
from .serializers import (
    CategorySerializer, MenuItemSerializer, CartSerializer,
    OrderSerializer, UserSerializer
)
from .permissions import IsManager, IsDeliveryCrew, IsCustomer

class MenuItemListView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    search_fields = ['title', 'category__title']
    ordering_fields = ['price', 'title']
    filterset_fields = ['category', 'featured']

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        elif self.request.method == 'POST':
            return [IsManager()]
        return [IsManager()]

class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        return [IsManager()]

class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        return [IsManager()]

class ManagerListView(generics.ListCreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsManager]

    def get_queryset(self):
        return User.objects.filter(groups__name='Manager')

    def create(self, request, *args, **kwargs):
        username = request.data.get('username')
        if not username:
            return Response({"detail": "Username required."}, status=status.HTTP_400_BAD_REQUEST)
        user = get_object_or_404(User, username=username)
        managers = Group.objects.get(name='Manager')
        managers.user_set.add(user)
        return Response({"detail": "User added to Manager group."}, status=status.HTTP_201_CREATED)

class ManagerRemoveView(generics.DestroyAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsManager]
    lookup_field = 'pk'

    def get_queryset(self):
        return User.objects.filter(groups__name='Manager')

    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        managers = Group.objects.get(name='Manager')
        managers.user_set.remove(user)
        return Response({"detail": "User removed from Manager group."}, status=status.HTTP_200_OK)

class DeliveryCrewListView(generics.ListCreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsManager]

    def get_queryset(self):
        return User.objects.filter(groups__name='Delivery crew')

    def create(self, request, *args, **kwargs):
        username = request.data.get('username')
        if not username:
            return Response({"detail": "Username required."}, status=status.HTTP_400_BAD_REQUEST)
        user = get_object_or_404(User, username=username)
        crew = Group.objects.get(name='Delivery crew')
        crew.user_set.add(user)
        return Response({"detail": "User added to Delivery crew group."}, status=status.HTTP_201_CREATED)

class DeliveryCrewRemoveView(generics.DestroyAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsManager]
    lookup_field = 'pk'

    def get_queryset(self):
        return User.objects.filter(groups__name='Delivery crew')

    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        crew = Group.objects.get(name='Delivery crew')
        crew.user_set.remove(user)
        return Response({"detail": "User removed from Delivery crew group."}, status=status.HTTP_200_OK)

class CartView(generics.ListCreateAPIView, generics.DestroyAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsCustomer]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        Cart.objects.filter(user=request.user).delete()
        return Response({"detail": "Cart cleared."}, status=status.HTTP_200_OK)

class OrderListView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    filterset_fields = ['status', 'delivery_crew', 'user', 'date']
    ordering_fields = ['date', 'total', 'status']
    search_fields = ['user__username', 'delivery_crew__username']

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Manager').exists():
            return Order.objects.all()
        elif user.groups.filter(name='Delivery crew').exists():
            return Order.objects.filter(delivery_crew=user)
        else:
            return Order.objects.filter(user=user)

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        return [IsCustomer()] 
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        order = serializer.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Manager').exists():
            return Order.objects.all()
        elif user.groups.filter(name='Delivery crew').exists():
            return Order.objects.filter(delivery_crew=user)
        else:
            return Order.objects.filter(user=user)

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        elif self.request.method == 'PUT':
            return [IsManager()]
        elif self.request.method == 'PATCH':
            user = self.request.user
            if user.groups.filter(name='Manager').exists():
                return [IsManager()]
            elif user.groups.filter(name='Delivery crew').exists():
                return [IsDeliveryCrew()]
        return [IsManager()]
    
    def patch(self, request, *args, **kwargs):
        order = self.get_object()
        user = request.user
        if user.groups.filter(name='Delivery crew').exists():
            # Delivery crew can only update status
            if 'status' not in request.data:
                return Response({"detail": "Only status can be updated."},
                                status=status.HTTP_400_BAD_REQUEST)
            order.status = request.data['status']
            order.save()
            return Response(OrderSerializer(order).data)
        return super().patch(request, *args, **kwargs)