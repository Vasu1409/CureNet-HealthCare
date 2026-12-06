from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import CartItem, Medicine, MedicineOrder

User = get_user_model()


class MedicineOrderFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="patient@example.com",
            password="StrongPassword123",
            full_name="Test Patient",
        )
        self.client.force_login(self.user)
        session = self.client.session
        session["auth_token"] = "test-token"
        session["user_data"] = {"full_name": "Test Patient", "email": "patient@example.com"}
        session.save()

        self.med = Medicine.objects.create(
            name="Paracetamol 500mg",
            description="Pain reliever and fever reducer",
            price=Decimal("45.00"),
            stock=10,
        )

    def test_medicine_list_search_filter_sort(self):
        Medicine.objects.create(
            name="Vitamin C",
            description="Immunity supplement",
            price=Decimal("120.00"),
            stock=0,
        )
        resp = self.client.get(reverse("medicine_list"), {"q": "Paracetamol", "stock": "in_stock"})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Paracetamol 500mg")
        self.assertNotContains(resp, "Vitamin C")

    def test_add_update_checkout_and_cancel_order(self):
        # Reject exceeding available stock
        resp = self.client.post(reverse("add_to_cart", args=[self.med.id]), {"quantity": 99}, follow=True)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(CartItem.objects.count(), 0)

        # Add 2 units to cart
        resp = self.client.post(reverse("add_to_cart", args=[self.med.id]), {"quantity": 2})
        self.assertEqual(resp.status_code, 302)
        cart_item = CartItem.objects.get(patient=self.user, medicine=self.med)
        self.assertEqual(cart_item.quantity, 2)

        # Increase quantity to 3 via update_cart_item
        resp = self.client.post(reverse("update_cart_item", args=[self.med.id]), {"action": "increase"})
        self.assertEqual(resp.status_code, 302)
        cart_item.refresh_from_db()
        self.assertEqual(cart_item.quantity, 3)

        # GET checkout page
        resp = self.client.get(reverse("checkout"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Paracetamol 500mg")

        # POST checkout with Cash on Delivery
        resp = self.client.post(
            reverse("checkout"),
            {
                "full_name": "Test Patient",
                "phone": "9876543210",
                "address": "123 Health Street",
                "city": "Chandigarh",
                "pincode": "160001",
                "payment_method": "cod",
            },
        )
        self.assertRedirects(resp, reverse("medicine_order_success"))

        self.med.refresh_from_db()
        self.assertEqual(self.med.stock, 7)
        self.assertEqual(CartItem.objects.count(), 0)

        order = MedicineOrder.objects.get(patient=self.user, medicine=self.med)
        self.assertEqual(order.quantity, 3)
        self.assertEqual(order.total_price, Decimal("135.00"))
        self.assertEqual(order.status, "pending")

        # Receipt renders on success page
        success_resp = self.client.get(reverse("medicine_order_success"))
        self.assertEqual(success_resp.status_code, 200)
        self.assertContains(success_resp, "Paracetamol 500mg")
        self.assertContains(success_resp, "135.00")

        # Orders page renders & cancelling restores stock
        orders_resp = self.client.get(reverse("my_medicine_orders"))
        self.assertEqual(orders_resp.status_code, 200)
        self.assertContains(orders_resp, "Pending")

        cancel_resp = self.client.post(reverse("cancel_medicine_order", args=[order.id]))
        self.assertRedirects(cancel_resp, reverse("my_medicine_orders"))
        order.refresh_from_db()
        self.med.refresh_from_db()
        self.assertEqual(order.status, "cancelled")
        self.assertEqual(self.med.stock, 10)
