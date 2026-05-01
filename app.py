import plotly.express as px
import pandas as pd

donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

print("Dataset Informations")
print(donnees.info())

print("Statistiques ")
print(donnees.describe())

figure = px.pie(donnees, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')

print("Les ventes par produit")
df_ventes_par_produit = donnees.groupby("produit")["qte"].sum().reset_index()
print(df_ventes_par_produit)

figure_ventes_par_produit = px.bar(df_ventes_par_produit, x="produit", y="qte", title="Ventes par produit", labels={"produit": "Produit", "qte": "Quantité vendue"})
figure_ventes_par_produit.write_html('ventes_par_produit.html')
print('ventes_par_produit.html généré avec succès !')

print("Le chiffre d'affaires par produit ")
donnees["ca"] = donnees["prix"] * donnees["qte"]
ca_par_produit = donnees.groupby("produit")["ca"].sum().reset_index()
print(ca_par_produit)

figure_ca_par_produit = px.bar(ca_par_produit, x="produit", y="ca", title="Chiffre d'affaires par produit", labels={"produit": "Produit", "ca": "Chiffre d'affaires"})
figure_ca_par_produit.write_html('chiffre_affaires_par_produit.html')
print('chiffre_affaires_par_produit.html généré avec succès !')
