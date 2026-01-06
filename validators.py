
import re
def valider_isbn(isbn):
    isbn_nettoye=isbn.replace("-","").replace(" ","")
    if len(isbn_nettoye)==10 or len(isbn_nettoye)==13:
        return isbn_nettoye.isdigit()
    return False

def valider_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None