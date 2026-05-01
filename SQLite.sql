SELECT * FROM ventes;

-- Le chiffre d'affaires total
SELECT 
SUM(prix * qte) AS CA_TOTAL
FROM ventes;

-- Les ventes par produit 
SELECT 
produit,
SUM(qte)
FROM ventes
GROUP BY produit;
-- Les ventes par région
SELECT
region,
SUM(qte)
FROM ventes
GROUP BY region
