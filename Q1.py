def get_dict_value(dct, path):
    value = dct
    for key in path.split('.'):
        if isinstance(value, dict) and key in value:
            value = value[key]
        else:
            return None
    return value

d = {
    "student": {
        "roll_number": "1",
        "class": "1st"
    }
}

print(get_dict_value(d, "student.roll_number"))
print(get_dict_value(d, "teacher.roll_number"))