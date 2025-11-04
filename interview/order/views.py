from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.views import APIView

from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer

class DeactivateOrderView(APIView):
    """
    POST /orders/<pk>/deactivate/  -> sets is_active=False on the order and returns the updated order
    """
    def post(self, request, pk):
        order = get_object_or_404(Order, pk=pk)
        if not order.is_active:
            return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)

        order.is_active = False
        order.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)

        order.is_active = False
        order.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)
