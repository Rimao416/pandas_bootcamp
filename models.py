from datetime import datetime
def creer_livre(id,titre,auteur,isbn,annee):
    return {
        "id":id,
        "titre":titre,
        "isbn":isbn,
        "auteur":auteur,
        "disponible":True,
        "nombre_eprunts":0,
        "date_ajout":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
def creer_utilisateur(id,nom,prenom,email,numero_carte):
    return {
        "id":id,
        "nom":nom,
        "prenom":prenom,
        "email":email,
        "numero_carte":numero_carte,
        "actif":True,
        "nombre_emprunts":0,
        "date_inscription":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def creer_emprunt(id, livre_id, utilisateur_id,date_emprunt,date_retour_prevue):
    return {
        "id":id,
        "livre_id":livre_id,
        "utilisateur_id":utilisateur_id,
        "date_emprunt":date_emprunt,
        "date_retour_prevue":date_retour_prevue,
        "date_retour_effctive":None,
        "en_cours":True,
        "penalite":0.0
    }

def creer_bibliotheque():
    return {
        "livres":[],
        "utilisateurs":[],
        "emprunts":[],
        "compteurs":{
            "livres":0,
            "utilisateurs":0,
            "emprunts":0
        }
    }