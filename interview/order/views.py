from django.shortcuts import get_object_or_404
from rest_framework import generics

from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderTagSerializer

    def get_queryset(self):
        order_pk = self.kwargs.get("order_pk")
        if order_pk:
            order = get_object_or_404(Order, pk=order_pk)
            return order.tags.all()
        return OrderTag.objects.all()

    def perform_create(self, serializer):
        tag = serializer.save()
        order_pk = self.kwargs.get("order_pk")
        if order_pk:
            order = get_object_or_404(Order, pk=order_pk)
            order.tags.add(tag)