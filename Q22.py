class Hospital:

    def __init__(self, hospital_name):
        self.hospital_name = hospital_name


class Patient(Hospital):

    def __init__(self, hospital_name, patient_name):
        super().__init__(hospital_name)
        self.__patient_name = patient_name

    def display(self):
        print("Hospital :", self.hospital_name)
        print("Patient :", self.__patient_name)

p = Patient("City Hospital", "Rahul")

p.display()