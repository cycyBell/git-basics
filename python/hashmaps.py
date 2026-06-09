import collections
import types


# collections.defaultdict

# A defaultdict automatically creates a default value for
# missing keys. This removes the need for manual 
# existence checks and helps you avoid KeyError 
# exceptions

products_dict = collections.defaultdict(list)

products = [
    ("Laptop", "Electronics"),
    ("Smartphone", "Electronics"),
    ("Desk", "Furniture"),
    ("Chair", "Furniture"),
    ("Headphones", "Electronics"),
    ("Sofa", "Furniture"),

]

for product, category in products:
    products_dict[category].append(product)

print(dict(products_dict))
print(products_dict["default_category"])  # Output: []

# collections.Counter

# Counter is a specialized hashmap designed for counting
# hashable objects. It is commonly used for analytics, frequency 
# tracking, and quick summaries.

page_visits = [ "home", "about", "contact", "home", "about" ]
visit_counts = collections.Counter(page_visits)
print(dict(visit_counts))  # Output: Counter({'home': 2, 'about': 2, 'contact': 1})

# collections.ChainMap

# ChainMap groups multiple dictionaries into a single logical hashmap. 
# This works well for layered configurations where values can be
#    overridden by higher priority scopes.

default_config = {"theme": "light", "language": "en"}
user_config = {"theme": "dark"}
config = collections.ChainMap(user_config, default_config)
print(config["theme"])  # Output: dark
print(config)

# types.MappingProxyType

# MappingProxyType provides a read-only view of a dictionary. 
# It is useful when you want to expose configuration or shared data
# while preventing accidental mutation.

original_dict = {"key1": "value1", "key2": "value2"}
read_only_dict = types.MappingProxyType(original_dict)
print(read_only_dict)  # Output: {'key1': 'value1', 'key2': 'value2'}
    