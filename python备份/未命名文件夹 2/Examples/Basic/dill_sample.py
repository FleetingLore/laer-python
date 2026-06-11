import dill

# Define a Python object (in this case, a dictionary)
data = {'name': 'John', 'age': 30, 'city': 'New York'}

# Serialize the object using dill
with open('data.pkl', 'wb') as file:
    dill.dump(data, file)

# Deserialize the object using dill
with open('data.pkl', 'rb') as file:
    loaded_data = dill.load(file)

# Print the original and loaded data
print("Original Data:", data)
print("Loaded Data:", loaded_data)
