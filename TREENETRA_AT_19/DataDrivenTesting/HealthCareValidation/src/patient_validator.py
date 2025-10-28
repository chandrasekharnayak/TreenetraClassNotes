def validate_patient_record(patient):
    required_fields = ['name', 'dob', 'gender', 'contact', 'address']

    for field in required_fields:
        if not patient.get(field):
            return False, f"{field} is required."

    if patient['gender'] not in ['Male', 'Female', 'Other']:
        return False, "Invalid gender."

    if 'insurance_id' in patient and not patient['insurance_id']:
        return False, "Insurance ID should not be blank if provided."

    return True, "Valid patient record."
