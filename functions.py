####################################################

# Autor: Ander Lifeng Sola
# Alias: Tupanditta :)
# Color Favorito: Azul Stich

# Fecha: Ma 20/01/2026
# Archivo: functions.py
# Descripción: Programar un Data Cleaner, FUNCIONES.

####################################################


#--------------   LIBRERÍAS
import re

#--------------   FUNCTIONS
#####   VALIDATING
def validating(user) -> dict[str, str]:
  validated_datas = {"Name": "Invalid Data", "Email": "Invalid Data", "Phone": "Invalid Data"}

  v_data_name = v_name(user[0])
  v_data_email = v_email(user[1])
  v_data_tel = v_tel(user[2])

  if v_data_name: validated_datas["Name"] = v_data_name

  if v_data_email: validated_datas["Email"] = v_data_email

  if v_data_tel: validated_datas["Phone"] = v_data_tel

  return validated_datas


#####   VALIDATIONS
def v_name(name) -> str|None:
  pattern_global = r"^[A-ZÑÁÉÍÓÚa-záéíóúñ]+(?: [A-ZÑÁÉÍÓÚa-záéíóúñ]+)+$"
  pattern_extrict = r"^[A-ZÑÁÉÍÓÚ][a-záéíóúñ]+(?: [A-ZÑÁÉÍÓÚ][a-záéíóúñ]+)+$"
  
  match_extrict = re.search(pattern_extrict, name)
  match_global = re.search(pattern_global, name)

  if match_extrict: return name
  elif match_global: return format_name(name)
  else: return None 

def v_email(email) -> str|None:
  pattern_extrict = r"^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)$"
  match_extrict = re.search(pattern_extrict, email)

  if match_extrict: return email
  else: return None 

def v_tel(phone_number) -> str|None:
  global_prefix = "34"

  if not(phone_number):
    return None
  
  clean_phone_number = re.sub(r'\D', '', str(phone_number))

  if clean_phone_number.startswith("00"):
    clean_phone_number = "+" + clean_phone_number[2::]
  elif len(clean_phone_number) == 11 and clean_phone_number.isdigit():
    clean_phone_number = "+" + clean_phone_number
  elif len(clean_phone_number) == 9 and clean_phone_number.isdigit():
    clean_phone_number = f"+{global_prefix}" + clean_phone_number

  pattern = rf"^\+({global_prefix}|\d{{2}})(\d{{3}})(\d{{2}})(\d{{2}})(\d{{2}})$"
  match = re.match(pattern, clean_phone_number)

  if not(match):
    return None
  
  formated_phone_number = f"+{match.group(1)} {match.group(2)} {match.group(3)} {match.group(4)} {match.group(5)}"
  return formated_phone_number


#####   FORMATS
def format_name(name) -> str:
  return " ".join([word.capitalize() for word in name.split()])


#####   DATA LISTS
def invalid_datas_list_func(invalid_users_information_dict) -> list:
  invalid_datas_list = []

  for key, value in invalid_users_information_dict.items():
    if value == "Invalid Data": invalid_datas_list.append(key)

  return invalid_datas_list

def generate_dicts(valid_users_information_dict, invalid_users_information_dict, information) -> tuple[dict, dict]:
  for id, user in enumerate(information):
    if len(user) != 3: 
      print(f"Datas missing in User [{id}]")
      print() #Visual jump
    else:
      validated_datas = validating(user)
      if "Invalid Data" in validated_datas.values():
        invalid_users_information_dict[id] = validated_datas
        invalid_users_information_dict[id]["invalid_datas"] = invalid_datas_list_func(validated_datas)
      else: 
        valid_users_information_dict[id] = validated_datas 

  return valid_users_information_dict, invalid_users_information_dict


#####   SHOW
def show_dict(dict_, valid) -> None:
  if valid: print("VALID USERS: ")
  else: print("INVALID USERS: ")

  for key, value in dict_.items():
    print(f'{key}: ')
    for value_key, value_value in value.items():
      print(f'{value_key}: {value_value}')
    print() #Visual jump