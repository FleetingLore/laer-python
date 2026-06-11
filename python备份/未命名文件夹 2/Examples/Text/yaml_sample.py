
import yaml

# Sample YAML data as a string
yaml_data = """
- name: John Doe
  age: 30
  city: New York
- name: Jane Smith
  age: 25
  city: Los Angeles
"""

# Load YAML data
parsed_data = yaml.safe_load(yaml_data)

# Access and manipulate the parsed data
for person in parsed_data:
    print(f"Name: {person['name']}")
    print(f"Age: {person['age']}")
    print(f"City: {person['city']}")
    print()

# Convert Python data back to YAML
converted_yaml = yaml.dump(parsed_data, default_flow_style=False)
print("Converted YAML:")
print(converted_yaml)
