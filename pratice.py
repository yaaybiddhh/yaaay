from datetime import datetime, timedelta
import random


class Plan:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class User:
    def __init__(self, user_id, name):
        self.id = user_id
        self.name = name


class Subscription:
    def __init__(self, user, plan):
        self.user = user
        self.plan = plan
        self.start_date = datetime.now()
        self.next_billing_date = self.start_date + timedelta(days=30)
        self.status = "Active"
        self.coupon = None


class Invoice:
    def __init__(self, user, amount):
        self.user = user
        self.amount = max(0, amount)
        self.status = "Pending"



class PaymentService:
    def process_payment(self, invoice):
        # Simulate random success/failure
        success = random.choice([True, False])
        return "Success" if success else "Failure"


class BillingService:
    def __init__(self):
        self.payment_service = PaymentService()

    def generate_invoice(self, subscription):
        amount = subscription.plan.price


        if subscription.coupon:
            if subscription.coupon["type"] == "percent":
                amount -= amount * (subscription.coupon["value"] / 100)
            elif subscription.coupon["type"] == "flat":
                amount -= subscription.coupon["value"]

        invoice = Invoice(subscription.user, amount)
        return invoice

    def process_billing(self, subscription):
        if subscription.plan.price == 0:
            return  # Free plan

        invoice = self.generate_invoice(subscription)
        retry_count = 0

        while retry_count < 3:
            result = self.payment_service.process_payment(invoice)
            print(f"Payment attempt {retry_count+1}: {result}")

            if result == "Success":
                invoice.status = "Paid"
                subscription.next_billing_date += timedelta(days=30)
                print("Payment successful\n")
                return
            else:
                retry_count += 1

        subscription.status = "Overdue"
        print("Payment failed. Subscription overdue\n")


class SubscriptionService:
    def subscribe(self, user, plan):
        sub = Subscription(user, plan)
        print(f"{user.name} subscribed to {plan.name}")
        return sub

    def upgrade(self, subscription, new_plan):
        today = datetime.now()
        remaining_days = (subscription.next_billing_date - today).days
        total_days = 30

        prorated_amount = (remaining_days / total_days) * new_plan.price

        print(f"Upgrading plan. Prorated charge: {round(prorated_amount, 2)}")

        subscription.plan = new_plan
        return prorated_amount

    def apply_coupon(self, subscription, coupon):
        subscription.coupon = coupon
        print(f"Coupon applied: {coupon}")



if __name__ == "__main__":

    free = Plan("Free", 0)
    pro = Plan("Pro", 10)
    enterprise = Plan("Enterprise", 30)


    user = User(1, "Bidhyaa")


    sub_service = SubscriptionService()
    billing_service = BillingService()


    subscription = sub_service.subscribe(user, pro)


    sub_service.apply_coupon(subscription, {"type": "percent", "value": 20})


    billing_service.process_billing(subscription)


    sub_service.upgrade(subscription, enterprise)


    billing_service.process_billing(subscription)