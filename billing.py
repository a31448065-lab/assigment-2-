class Invoice:
    """Manages billing, insurance claims, and payments for a visit."""
    def __init__(self, appt_id, patient_id, consultation_fee=100.00):
        self._appt_id = appt_id
        self._patient_id = patient_id
        self._line_items = {"Consultation Fee": consultation_fee}
        self._total_charge = consultation_fee
        self._insurance_coverage = 0.00
        self._co_pay = 0.00
        self._amount_due = consultation_fee
        self._payment_status = "PENDING" # PENDING, PAID, CLAIMED

    # Add Charges
    def add_service_charge(self, service_name, amount):
        self._line_items[service_name] = amount
        self._total_charge += amount
        self._amount_due = self._total_charge - self._insurance_coverage # Recalculate
        
    # Insurance and Payment
    def apply_insurance(self, patient_insurance_id, coverage_percent=0.80, co_pay_flat=20.00):
        """Applies insurance coverage and calculates co-pay/due amount."""
        self._insurance_coverage = self._total_charge * coverage_percent
        self._co_pay = self._total_charge - self._insurance_coverage
        self._amount_due = self._co_pay
        
        self._payment_status = "CLAIMED"
        return {"insurance_covered": self._insurance_coverage, "co_pay": self._co_pay}

    def process_payment(self, amount_paid, payment_method):
        """Records payment and updates status."""
        if amount_paid >= self._amount_due:
            self._amount_due = 0.00
            self._payment_status = "PAID"
            return f"Payment of ${amount_paid:.2f} processed via {payment_method}. Status: PAID."
        else:
            return f"Payment failed. Amount due: ${self._amount_due:.2f}"

    # Getters
    def get_summary(self):
        return {
            "total_charge": self._total_charge,
            "insurance_coverage": self._insurance_coverage,
            "co_pay": self._co_pay,
            "amount_due": self._amount_due,
            "status": self._payment_status,
            "line_items": self._line_items
        }

    def __str__(self):
        return f"Invoice for Appt {self._appt_id}: Total - ${self._total_charge:.2f}, Due - ${self._amount_due:.2f}, Status: {self._payment_status}"
    
    def display(self):
        print(str(self))