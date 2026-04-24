from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UpiPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹ {amount} Successfully using UPI")


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹ {amount} Successfully using Card.")


class PaypalPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹ {amount} Successfully using Paypal.")


class RazorpayPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹ {amount} Successfully using Razorpay.")


def make_payment(payment_method, amount):
    payment_method.pay(amount)


make_payment(CardPayment(), 5100)
make_payment(PaypalPayment(), 39000)
make_payment(RazorpayPayment(), 4900)
