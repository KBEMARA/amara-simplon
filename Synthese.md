# Analyse des Ventes
## Analyse de jeu de données
```sql
SELECT * FROM VENTES
```
```python
import pandas as pd

donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

print("Dataset Informations")
print(donnees.info())

print("Statistiques ")
print(donnees.describe())
```
### Analyse statistique

On observe que les prix sont très proches et qu’il y a peu de variation :
- Moyenne : **14.74**
- Minimum : **10**
- Maximum : **20**

On observe également que les quantités varient beaucoup, ce qui indique que les ventes sont très différentes selon les produits ou les régions:

- Moyenne : **86**
- Minimum : **25**
- Maximum : **200**
- Écart-type : **41.9**

##  Synthèse des résultats
Ce dataset représente des ventes comprenant les produits, prix, quantités et régions.
### a- le chiffre d'affaires total
```sql
SELECT 
SUM(prix * qte) AS CA_TOTAL
FROM ventes
```
```python
import pandas as pd

donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

print("le chiffre d'affaires total ")
donnees["CA"] = donnees["qte"] * donnees["prix"]
ca_total = donnees["CA"].sum()
print(ca_total)
```
Chiffre d’affaires total est de `44825`.
Le chiffre d’affaires global montre une activité commerciale stable sur la période étudiée.

### b- Les ventes par produit 
```sql
SELECT 
produit,
SUM(qte)
FROM ventes
GROUP BY produit
```
```python
import pandas as pd
donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')
df_vente_par_produit = donnees.groupby("produit")["qte"].sum()
print(df_vente_par_produit)
```
- Produit A : **1750**
- Produit B : **1055**
- Produit C : **575**

Le Produit A est le plus vendu sur la période étudiée. Il représente une part importante des ventes, ce qui montre une dépendance au produit A. Les produits B et C ont des ventes plus faibles.
### c- Les ventes par région 
```sql
SELECT
region,
SUM(qte)
FROM ventes
GROUP BY region
```
```python
import pandas as pd
donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')
df_vente_region = donnees.groupby("region")["qte"].sum()
print(df_vente_region)
```

- Nord : **1605**
- Sud : **1775**

Les ventes sont relativement équilibrées entre les deux régions. La région Sud a enregistré plus de ventes que la région Nord, mais l’écart reste faible.

##  Conclusion générale

Cette analyse met en évidence une activité commerciale globalement stable sur la période étudiée.
Le Produit A représente la majorité des ventes et constitue le principal moteur du chiffre d’affaires. Les ventes sont relativement équilibrées entre les régions Nord et Sud, même si la région Sud présente de meilleures performances.


## Présentation graphique

### Les ventes par produit
![Graphique des ventes](ventes_par_produit.png)
### Chiffre d'affaires par produit 
![Graphique de chiffre d'arraires](chiffre_affaires_par_produit.png)

