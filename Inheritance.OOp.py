"""
Hospital Management System - Object-Oriented Programming Demonstration

This program models a simple hospital environment using OOP concepts such as
inheritance, composition, and encapsulation. It defines classes for different
roles in a hospital (Doctor, Nurse, Patient) which inherit from a common
Person base class. It also manages appointments and billing, all wrapped
inside a Hospital management class.

Main Features:
- Add doctors and nurses to the hospital
- Admit and discharge patients
- Book and display appointments
- Calculate patient bills

This project is designed for practicing OOP structures in Python.
"""


class Person:
    """Base class representing a general person in the hospital system."""

    def __init__(self, name: str, age: int, phone: int, address: str):
        self.name = name
        self.age = age
        self.phone = phone
        self.address = address

    def show_info(self):
        """Display the basic personal information of the individual."""
        print(f"Name: {self.name}, Age: {self.age}, Phone: {self.phone}, Address: {self.address}")


class Doctor(Person):
    """Represents a doctor, inherits from Person and includes professional details."""

    def __init__(self, name, age, phone, address, specialization, licence_num, years_experience, consultation_fee):
        super().__init__(name, age, phone, address)
        self.specialization = specialization
        self.licence_num = licence_num
        self.years_experience = years_experience
        self.consultation_fee = consultation_fee

    def show_info(self):
        """Display detailed information about the doctor."""
        super().show_info()
        print(f"Specialization: {self.specialization}, Licence: {self.licence_num}, "
              f"Experience: {self.years_experience} years, Fee: {self.consultation_fee}")


class Patient(Person):
    """Represents a patient, including medical records and assigned doctor."""

    def __init__(self, name, age, phone, address, medical_record_id, admission_date, symptoms, assigned_doctor):
        super().__init__(name, age, phone, address)
        self.medical_record_id = medical_record_id
        self.admission_date = admission_date
        self.symptoms = symptoms
        self.assigned_doctor = assigned_doctor

    def show_info(self):
        """Display full information about the patient."""
        super().show_info()
        print(f"Record ID: {self.medical_record_id}, Symptoms: {self.symptoms}, "
              f"Assigned Doctor: {self.assigned_doctor.name}")


class Nurse(Person):
    """Represents a nurse, includes department and shift details."""

    def __init__(self, name, age, phone, address, department, shift_timing, patient_capacity):
        super().__init__(name, age, phone, address)
        self.department = department
        self.shift_timing = shift_timing
        self.patient_capacity = patient_capacity

    def show_info(self):
        """Display the nurse's information."""
        super().show_info()
        print(f"Department: {self.department}, Shift: {self.shift_timing}, "
              f"Patient Capacity: {self.patient_capacity}")


class Appointment:
    """Represents an appointment between a patient and a doctor on a specific date and time."""

    def __init__(self, patient, doctor, date, time):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def __str__(self):
        """Return a readable representation of the appointment."""
        return f"{self.patient.name} → Dr. {self.doctor.name} on {self.date} at {self.time}"

class Hospital:
    """Central management system that keeps track of staff, patients, and appointments."""
    def __init__(self):
        self.patients = []
        self.doctors = []
        self.nurses = []
        self.appointments = []

    def admit_patient(self, patient):
        """Add a patient to the hospital's admitted list."""
        self.patients.append(patient)
        print(f"{patient.name} has been admitted.")

    def discharge_patient(self, patient):
        """Remove a patient from the hospital after treatment"""
        if patient in self.patients:
            self.patients.remove(patient)
            print(f"{patient.name} has been discharged.")

    def add_doctor(self, doctor):
        """Register a Doctor in the hospital"""
        self.doctors.append(doctor)
        print(f"Doctor {doctor.name} was added.")

    def add_nurse(self, nurse):
        """Register a nurse in the hospital"""
        self.nurses.append(nurse)
        print(f"Nurse {nurse.name} was added.")

    def book_appointment(self, appointment):
        """Schedule a new appointment."""
        self.appointments.append(appointment)
        print(f"Appointment booked: {appointment}")

    def show_appointments(self):
        """Display all schedule appointments"""
        print("Scheduled Appointments:")
        for app in self.appointments:
            print(app)

def calculate_bill(consultation_fee, days_admitted, room_rate=100):
    """calculate the total hospital bill for a patient"""
    total = consultation_fee + (days_admitted * room_rate)
    return f"Total Bill: GHS {total:.2f}"

if __name__ == "__main__":
    # Example usage of the system
    my_hospital = Hospital()

    dr_smith = Doctor("John Smith", 45, 1234567, "Accra", "Cardiology", 364757, 20, 250)
    my_hospital.add_doctor(dr_smith)

    nurse_anna = Nurse("Anna Asante", 30, 249876543, "Kumasi", "Cardiology", "Night", 10)
    my_hospital.add_nurse(nurse_anna)

    patient_kofi = Patient("Kofi Mensah", 35, 201112233, "Takoradi", "MR1001", "2025-07-30",
                           "Chest Pain", dr_smith)
    my_hospital.admit_patient(patient_kofi)

    app1 = Appointment(patient_kofi, dr_smith, "2025-07-31", "09:00 AM")
    my_hospital.book_appointment(app1)

    my_hospital.show_appointments()

    print(calculate_bill(dr_smith.consultation_fee, days_admitted=3))