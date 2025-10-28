def validate_patient_data(record):
    if not record.get("name"):
        return False,"Name is required"
    if not record.get("dob"):
        return False,"DOB is required"
    if record.get("gender")  not in ["Male","Female"]:
        return False, "Gender must be required, Male or Female"
    if not record.get("contact"):
        return False , "Contact number is required"
    if not record.get("address"):
        return False, "Adress is required"
    if "insurance_id" in record and record["insurance_id"]=="":
        return True , "Insurance ID should not be blank  if is present"

    return True,"Valid patient record"

# import json
#
# def load_patient_data():
#     with open(r"C:\Users\CHANDRASEKHAR\PycharmProjects\TREENETRAYoga\TREENETRACLASSNOTES\TREENETRA_AT_19\DataDrivenTesting\MarkerUse\data\test_data_patient_validation.json") as f:
#         return json.load(f)
#
# print(load_patient_data())



