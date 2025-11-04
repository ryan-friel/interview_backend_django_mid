from django.shortcuts import render
from rest_framework import generics
from rest_framework.exceptions import ParseError
from django.utils.dateparse import parse_datetime, parse_date
import datetime
from typing import Optional

from interview.order.models import Order, OrderTag
from interview.order.serializers import OrderSerializer, OrderTagSerializer

# Create your views here.
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderTagListCreateView(generics.ListCreateAPIView):
    queryset = OrderTag.objects.all()
    serializer_class = OrderTagSerializer


class OrdersBetweenDatesView(generics.ListAPIView):
    """
    GET /orders/between/?start=YYYY-MM-DD[Thh:mm:ss]&embargo=YYYY-MM-DD[Thh:mm:ss]
    Returns orders with start_date >= start AND embargo_date <= embargo.
    Both query params are required.
    """
    serializer_class = OrderSerializer

    def _to_datetime(self, date_str: Optional[str]) -> Optional[datetime.datetime]:
        if not date_str:
            return None
        parsed_datetime = parse_datetime(date_str)
        if parsed_datetime:
            return parsed_datetime
        parsed_date = parse_date(date_str)
        if parsed_date:
            return datetime.datetime.combine(parsed_date, datetime.time.min)
        return None

    def get_queryset(self):
        start_param = self.request.query_params.get("start")
        embargo_param = self.request.query_params.get("embargo")

        if not start_param or not embargo_param:
            raise ParseError("Both 'start' and 'embargo' query parameters are required (ISO date or datetime).")

        start_datetime = self._to_datetime(start_param)
        embargo_datetime = self._to_datetime(embargo_param)

        if not start_datetime or not embargo_datetime:
            raise ParseError("Could not parse 'start' or 'embargo' as ISO date/datetime.")

        return Order.objects.filter(start_date__gte=start_datetime, embargo_date__lte=embargo_datetime)
