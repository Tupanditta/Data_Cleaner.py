####################################################

# Autor: Ander Lifeng Sola
# Alias: Tupanditta :)
# Color Favorito: Azul Stich

# Fecha: Ma 20/01/2026
# Archivo: main.py
# Descripción: Programar un Data Cleaner, MAIN.

####################################################


#--------------   LIBRERÍAS
import functions


#--------------   MAIN
def main(information):
  valid_users_information_dict = {}
  invalid_users_information_dict = {}

  valid_users_information_dict, invalid_users_information_dict = functions.generate_dicts(valid_users_information_dict, invalid_users_information_dict, information)
  
  functions.show_dict(valid_users_information_dict, valid=True)
  functions.show_dict(invalid_users_information_dict, valid=False)


#--------------   EXAMPLES
information = [["Ander SOla", "tupanditta@gmail.com", "688-000-000"], 
                ["Ander", "tupanditta@gmail.com", "8999097"], 
                ["ander SOla", "tupanditta@gamil", "688000000"],
                ["ander SOla", "tupanditta@gmail.com", "++0063688000000"]]

main(information)