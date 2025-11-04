from django.urls import reverse
from django.utils import timezone
from datetime import datetime as dt
from rest_framework.test import APITestCase
from interview.inventory.models import Inventory, InventoryLanguage, InventoryType

class SimpleInventoryDateTests(APITestCase):
    def setUp(self):
        tz = timezone.get_current_timezone()
        lang, _ = InventoryLanguage.objects.get_or_create(name="test-language")
        typ, _ = InventoryType.objects.get_or_create(name="test-type")

        # two items: one before and one after the cutoff
        self.old = Inventory.objects.create(
            name="old",
            created_at=timezone.make_aware(dt(2025, 11, 1, 0, 0, 0), tz),
            metadata={},
            language=lang,
            type=typ,
        )
        self.new = Inventory.objects.create(
            name="new",
            created_at=timezone.make_aware(dt(2025, 11, 4, 0, 0, 0), tz),
            metadata={},
            language=lang,
            type=typ,
        )
        self.url = reverse("inventory-list")

    def test_returns_only_items_after_date(self):
        resp = self.client.get(self.url, {"created_after": "2025-11-02"})
        assert resp.status_code == 200
        names = [item["name"] for item in resp.json()]
        assert "new" in names

    def test_invalid_date_returns_400(self):
        resp = self.client.get(self.url, {"created_after": "not-a-date"})
        assert resp.status_code == 400