class Vehicle:
	def __init__(self, name, model=None):
		self.name = name
		self.model = model

	def __str__(self):
		return f"Vehicle: {self.name}, Model: {self.model or 'Belum diisi'}"


# Model bersifat opsional, jadi cukup masukkan nama.
vehicle = Vehicle(name="Toyota")
print(vehicle)
