
liste_apprenants=[]
apprenants={}
liste_presence=0


def afficher_menu():
    print("--------------MENU-----------------")
    print("1 : Ajouter un apprenant")
    print("2 : Enregistrer la presence pour la sceance du jour")
    print("3 : Afficher les apprenants présents")
    print("4 : Calculer le taux de présence")
    print("5 : Quitter")
    print("")



def ajouter_etudiant():
    
        id_apprenant=input("Entrez l'identifiant")
        for apprnt in liste_apprenants:
            if apprnt["id"] == id_apprenant:
                print("Cet identifiant existe Deja ")
                return
         
        nom_apprenant = input("nom de l'apprenant")
        prenom_apprenant = input("prenom de l'apprenant")
        promotion_apprenant = input("promo de l'apprenant")
        apprenants = {
            "id" : id_apprenant,
            "nom":nom_apprenant,
            "prenom":prenom_apprenant,
            "promo": promotion_apprenant ,
            "present":False
        }
        print("Apprenant ajoute avec succes")
        print ("Erreur lors de l'ajout") 
        liste_apprenants.append(apprenants)
        for cle, valeur in apprenants.items():
            print(f"{cle} : {valeur}")
        print(liste_apprenants) 
        
        
def Enregistrer_Presence():
    print(liste_apprenants)
    if len(liste_apprenants)==0:
        print("Il n'y a pas d'etudiant")
    else:
        for i in liste_apprenants:

            print(f"L'apprenant {i["id"]} {i["nom"]},{i["prenom"]},{i["promo"]} est-il present?")
            presence=input("True ou False")
            if presence=="False":
                i["present"]=False
            
            if presence=="True":
                i["present"]=True
        print(f"L'apprenant{i}est ")
            
            
   
def Affiche_Present():
     print("Liste de Presence du jour")
     for p in liste_apprenants:
        if p["present"]==True:
            print(f"L'apprenant {p["id"]} {p["nom"]},{p["prenom"]},{p["promo"] }")


            
       

         


def Taux_Presence():
    
    if len(liste_apprenants)==0:
        print("pas d'apprenants present")
    else:
        nombrePresent = 0
        for  i in liste_apprenants:
            if  i["present"]==True:
                nombrePresent = nombrePresent+1 
        tauxPresence=(nombrePresent/len(liste_apprenants))*100           
    print(tauxPresence)



def main():
    while True:
        afficher_menu()

        choix = int(input('Donnez un nombre entre 1 et 5'))

        if choix == 1:
            ajouter_etudiant()
        elif choix == 2:
            Enregistrer_Presence() 
        elif choix == 3: 
            Affiche_Present()
        elif choix == 4:
            Taux_Presence()
        else: 
            break
        print("Fin du programme")   


main()