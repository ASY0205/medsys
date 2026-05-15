from jinja2 import Template

template = Template("""
{% set matched = items | selectattr("id", "==", 1) | list %}
Matched count: {{ matched | length }}
""")

items_list = [{'id': 1, 'name': 'one'}, {'id': 2, 'name': 'two'}]

print(template.render(items=items_list))
