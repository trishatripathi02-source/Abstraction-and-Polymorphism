class India():
    def capital(self):
        print("New Delhi is the Capital of India.")

    def language(self):
         print("Hindi is the most vastly spoken language throughout India")

    def typeofgov(self):
        print("India is a Democracy")

class France():
    def capital(self):
        print("Paris is the capital of France")

    def language(self):
         print("French is the official and dominant language of France")
        
    def typeofgov(self):
         print("France is a democracy")

obj_ind = India()
obj_fce = France()

for country in (obj_ind, obj_fce):
    country.capital()
    country.language()
    country.typeofgov