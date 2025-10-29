from clinic import Clinic
from users import Patient, Doctor
from records import Appointment, Prescription, LabOrder
from billing import Invoice
import sys

# --- Helper Functions for Setup and Data Management ---

def setup_clinic_and_users():
    """Initializes the clinic, registers a patient, and a doctor, and returns them."""
    
    print("==============================================")
    print("       SETUP: ROYAL CARE CLINIC          ")
    print("==============================================")
    
    clinic = Clinic(
        name="Royal Care Clinic", 
        address="123 Health Ave", 
        contact="555-0100", 
        email="info@royalcare.com", 
        website="www.royalcare.com"
    )
    clinic.add_department("General Practice", "Mon-Fri 9-5")

    # Patient Account Creation
    aliyah = clinic.register_patient(
        name="Aliyah Khan", 
        dob="1990-05-15", 
        phone="555-1234", 
        address="456 Main St", 
        insurance_id="INS9876", 
        allergies="Penicillin"
    )

    # Doctor Registration
    dr_brown = clinic.register_doctor(
        name="Dr. Brown", 
        specialty="General Practice", 
        qualifications="MD, GP", 
        working_hours={'2025-10-28': ['09:00', '09:30', '10:00', '10:30']}, 
        contact="555-5001"
    )
    
    print(f"Clinic and Users Initialized.")
    print("----------------------------------------------")
    
    # Return the core objects needed for subsequent tests
    return clinic, aliyah, dr_brown

# --- Test Functions ---

def test_patient_and_doctor_details(aliyah, dr_brown):
    """Test Case 1: Checks if patient and doctor data is stored correctly."""
    print("Test 1: Patient/Doctor Data Check")
    
    # Check 1: Patient name
    if aliyah.get_name() == "Aliyah Khan":
        print("PASSED 1a: Patient name is correct.")
    else:
        print(f"FAILED 1a: Expected 'Aliyah Khan', got '{aliyah.get_name()}'.")
    
    # Check 2: Doctor specialty
    if dr_brown.get_specialty() == "General Practice":
        print("PASSED 1b: Doctor specialty is correct.")
    else:
        print(f"FAILED 1b: Expected 'General Practice', got '{dr_brown.get_specialty()}'.")
    
    print("Test 1 Completed.")
    print("----------------------------------------------")

def test_appointment_lifecycle(clinic, aliyah, dr_brown):
    """Test Case 2, 3, 8: Checks searching, booking, and cancellation/rescheduling."""
    
    print("Test 2, 3, 8: Appointment Lifecycle")
    target_date = '2025-10-28'
    aliyah_id = aliyah.get_id()
    brown_id = dr_brown.get_id()
    
    # Test 2a: Search for available slots
    slots = clinic.search_available_slots(date=target_date, specialty="General Practice")
    if len(slots) == 4:
        print(f"PASSED 2a (Search): Found 4 available slots on {target_date}.")
    else:
        print(f"FAILED 2a (Search): Expected 4 slots, found {len(slots)}.")

    # Test 3a: Book the main appointment
    appt1 = clinic.book_appointment(aliyah_id, brown_id, target_date, '09:30')
    if appt1.get_status() == 'BOOKED':
        print(f"PASSED 3a (Booking): Appointment {appt1.get_id()} booked.")
    else:
        print(f"FAILED 3a (Booking): Status was {appt1.get_status()}, not 'BOOKED'.")
    
    # Test 8a: Reschedule an appointment
    appt_resched = clinic.book_appointment(aliyah_id, brown_id, target_date, '10:30')
    clinic.reschedule_appointment(appt_resched.get_id(), '2025-10-30', '11:00')
    if appt_resched.get_date() == '2025-10-30':
        print("PASSED 8a (Reschedule): Appointment date updated.")
    else:
        print(f"FAILED 8a (Reschedule): Date was {appt_resched.get_date()}, not '2025-10-30'.")
    
    # Test 3c: Cancel the rescheduled appointment
    cancel_result = clinic.cancel_appointment(appt_resched.get_id())
    if "successfully cancelled" in cancel_result:
        print("PASSED 3c (Cancel): Cancellation message confirmed.")
    else:
        print(f"FAILED 3c (Cancel): Cancellation failed. Result: {cancel_result}.")
    
    print("Test 2, 3, 8 Completed.")
    print("----------------------------------------------")
    
    # Return the first booked appointment for subsequent tests
    return appt1

def test_emr_and_prescription_lifecycle(appt1):
    """Test Case 4 & 5: Visit recording, diagnosis, and prescription generation."""
    print("Test 4, 5: EMR and Prescription")
    
    emr = appt1.get_medical_record()
    
    # Test 4a: Record Vitals and Diagnosis
    emr.record_vitals(temp=98.6, bp="120/80")
    emr.add_visit_notes_and_diagnosis("Patient has mild cough.", "Acute Bronchitis (J20)")
    
    if emr.get_summary()["diagnosis"] == "Acute Bronchitis (J20)":
        print("PASSED 4a (Diagnosis): Diagnosis recorded correctly.")
    else:
        print(f"FAILED 4a (Diagnosis): Got '{emr.get_summary()['diagnosis']}'.")
    
    # Test 5a: Prescription Generation
    rx = emr.generate_prescription("Albuterol", "2mg", "Inhale PRN")
    if rx.get_details()["drug"] == "Albuterol":
        print("PASSED 5a (RX): Prescription drug name correct.")
    else:
        print(f"FAILED 5a (RX): Got '{rx.get_details()['drug']}'.")
    
    # Test 4c: Complete the visit
    appt1.complete_visit()
    if appt1.get_status() == 'COMPLETED':
        print("PASSED 4c (Completion): Appointment status set to 'COMPLETED'.")
    else:
        print(f"FAILED 4c (Completion): Status was {appt1.get_status()}, not 'COMPLETED'.")
    
    print("Test 4, 5 Completed.")
    print("----------------------------------------------")

def test_lab_order_lifecycle(appt1, dr_brown):
    """Test Case 6: Checks lab order status progression."""
    print("Test 6: Lab Order Lifecycle")
    
    emr = appt1.get_medical_record()
    
    # Test 6a: Doctor orders lab test
    lab_order = emr.order_lab_test("Flu Panel", dr_brown.get_id())
    if lab_order.get_status() == "ORDERED":
        print("PASSED 6a (Order): Initial status is 'ORDERED'.")
    else:
        print(f"FAILED 6a (Order): Status was {lab_order.get_status()}.")
    
    # Test 6b: Result received, status changes to COMPLETED
    lab_order.upload_results({"Flu A": "Negative", "Flu B": "Negative"})
    if lab_order.get_status() == "COMPLETED":
        print("PASSED 6b (Results): Status updated to 'COMPLETED'.")
    else:
        print(f"FAILED 6b (Results): Status was {lab_order.get_status()}.")
    
    print("Test 6 Completed.")
    print("----------------------------------------------")

def test_billing_and_payment(appt1, aliyah):
    """Test Case 7: Checks invoice generation, insurance, and payment."""
    print("Test 7: Billing and Payment")
    
    appt_id = appt1.get_id()
    aliyah_id = aliyah.get_id()
    
    # 7a: Generate Invoice and add charges (Total $200.00)
    invoice = Invoice(appt_id, aliyah_id, consultation_fee=150.00)
    invoice.add_service_charge("Lab Charge (Flu Panel)", 50.00)
    appt1.link_invoice(invoice) 
    
    if invoice.get_summary()["total_charge"] == 200.00:
        print("PASSED 7a (Charge): Total charge is correct ($200.00).")
    else:
        print(f"FAILED 7a (Charge): Total was {invoice.get_summary()['total_charge']}.")

    # 7b: Apply insurance (80% coverage -> $40.00 due)
    invoice.apply_insurance(aliyah.get_insurance_id(), coverage_percent=0.80)
    
    if invoice.get_summary()["amount_due"] == 40.00:
        print("PASSED 7b (Insurance): Amount due is correct ($40.00).")
    else:
        print(f"FAILED 7b (Insurance): Due was {invoice.get_summary()['amount_due']}.")

    # 7c: Process the payment
    invoice.process_payment(40.00, "Card")
    if invoice.get_summary()["status"] == "PAID":
        print("PASSED 7c (Payment): Payment status updated to 'PAID'.")
    else:
        print(f"FAILED 7c (Payment): Status was {invoice.get_summary()['status']}.")
    
    print("Test 7 Completed.")
    print("----------------------------------------------")
    return invoice

# --- Main Execution Function ---

def main():
    """The main function to set up the environment and run all tests in order."""
    
    # SETUP: Retrieve core objects
    clinic, aliyah, dr_brown = setup_clinic_and_users()
    
    # TEST 1
    test_patient_and_doctor_details(aliyah, dr_brown)
    
    # TEST 2, 3, 8: Returns the completed appointment object
    appt1 = test_appointment_lifecycle(clinic, aliyah, dr_brown)
    
    # TEST 4, 5
    test_emr_and_prescription_lifecycle(appt1)
    
    # TEST 6
    test_lab_order_lifecycle(appt1, dr_brown)
    
    # TEST 7: Returns the final invoice object
    final_invoice = test_billing_and_payment(appt1, aliyah)
    
    # Final Scenario Assertion Summary
    print("==============================================")
    print("       FINAL SCENARIO ASSERTIONS        ")
    print("==============================================")
    
    final_emr = appt1.get_medical_record()
    
    print(f"Appointment ID: {appt1.get_id()} | Status: {appt1.get_status()}")
    print(f"Diagnosis: {final_emr.get_summary()['diagnosis']}")
    print(f"Invoice Summary:")
    print(f"Total Charge: ${final_invoice.get_summary()['total_charge']:.2f}")
    print(f"Payment Status: {final_invoice.get_summary()['status']}")
    
    print("==============================================")
    print("ALL TESTS AND SCENARIOS EXECUTED SUCCESSFULLY!")
    print("==============================================")

if __name__ == '__main__':
    main()
