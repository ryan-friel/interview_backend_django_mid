from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from datetime import date, timedelta

from interview.inventory.models import Inventory
from interview.order.models import Order



class DeactivateOrderViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        # minimal Inventory creation - adjust fields if your Inventory model requires more
        self.inventory = Inventory.objects.create(name="Test Inventory", metadata={})
        self.start_date = date.today()
        self.embargo_date = self.start_date + timedelta(days=10)

    def test_deactivate_active_order(self):
        order = Order.objects.create(
            inventory=self.inventory,
            start_date=self.start_date,
            embargo_date=self.embargo_date,
            is_active=True,
        )

        url = reverse("order-deactivate", args=[order.pk])
        resp = self.client.post(url)

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        order.refresh_from_db()
        self.assertFalse(order.is_active)
        # response should include updated is_active flag
        self.assertIn("is_active", resp.data)
        self.assertFalse(resp.data["is_active"])

    def test_deactivate_already_inactive_returns_200(self):
        order = Order.objects.create(
            inventory=self.inventory,
            start_date=self.start_date,
            embargo_date=self.embargo_date,
            is_active=False,
        )

        url = reverse("order-deactivate", args=[order.pk])
        resp = self.client.post(url)

        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        order.refresh_from_db()
        self.assertFalse(order.is_active)