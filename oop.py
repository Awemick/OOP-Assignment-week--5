# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Inherited class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.__storage = storage  # Private attribute (Encapsulation)
        self.battery = battery

    # Getter for storage
    def get_storage(self):
        return self.__storage

    # Setter for storage
    def upgrade_storage(self, new_storage):
        if new_storage > self.__storage:
            self.__storage = new_storage
            print(f"Storage upgraded to {self.__storage} GB")
        else:
            print("Upgrade must be larger than current storage!")

    def phone_info(self):
        return f"{self.device_info()} | {self.__storage}GB | {self.battery}mAh"


# Create objects
phone1 = Smartphone("Samsung", "S24", 128, 5000)
phone2 = Smartphone("iPhone", "15 Pro", 256, 4200)

print(phone1.phone_info())
print(phone2.phone_info())

# Try upgrading storage
phone1.upgrade_storage(256)
print(phone1.phone_info())
