# Site de bourses mis à jour chaque jour

## Mise en ligne gratuite (≈ 10 min)
1. Crée un compte GitHub, puis un dépôt public (ex. `bourses`) et téléverse tout ce dossier.
2. Settings → Pages → Source : « Deploy from a branch », branche `main`, dossier `/ (root)`.
3. Settings → Actions → General → Workflow permissions : « Read and write ».
4. Le workflow `.github/workflows/daily.yml` lance `scripts/update.py` chaque jour (10 h UTC) et met à jour `data/scholarships.json`. Test manuel : onglet Actions → « Mise à jour quotidienne » → Run workflow.

## Catégories
Quatre onglets : Bourses, Licence, Master, Doctorat/thèse. Chaque fiche est classée automatiquement par mots-clés du titre et du résumé (PhD/doctoral/thèse → Doctorat ; master/MSc/MPhil → Master ; bachelor/licence → Licence ; scholarship/bourse → Bourses). Tu peux forcer la catégorie avec la colonne `category` du CSV ou le champ `category` d'un flux.

## Limite importante : les grands sites d'offres
jobs.ac.uk, EURAXESS, FindAPhD, ScholarshipDB, etc. n'offrent pas de réutilisation libre de leurs annonces, et en aspirer le contenu automatiquement peut violer leurs conditions d'utilisation. Le script ne les « scrape » donc pas. Voies légitimes : (1) leurs flux RSS/alertes si leurs conditions permettent la republication (à vérifier site par site), (2) un accord ou une API officielle, (3) des offres envoyées directement par des professeurs et des universités, que tu ajoutes dans le CSV, (4) les flux RSS publiés par les universités et organismes de bourses eux-mêmes.

## Alimenter les bourses (aucune n'est incluse : je n'invente pas de données)
- **Manuel** : ajoute une ligne dans `data/manual.csv` (title, provider, url, deadline, amount, level, country, field, summary). Date au format AAAA-MM-JJ.
- **Automatique** : ajoute dans `sources.json` des flux RSS/Atom que tu as le droit de réutiliser :
  `{"feeds":[{"url":"https://…/rss","provider":"Nom","country":"Canada","level":"Maîtrise","field":"Sols"}]}`
- Les bourses expirées disparaissent seules. Les flux RSS n'ont pas toujours la date limite : complète-la dans le CSV.

## Revenus possibles (par ordre de réalisme)
1. Affiliation (outils de candidature, tests de langue, cours) : mets les liens dans les fiches ou le pied de page.
2. Publicité (Google AdSense) : après approbation, colle le bloc dans `#ad-top` ; il faut du trafic et du contenu original.
3. Infolettre ou liste « bourses de ma spécialité » avec abonnement payant, une fois l'audience établie.
Le trafic vient surtout du référencement : une page par pays/niveau/domaine et un nom de domaine dédié (~15 $/an) aident.

## Règles à respecter
- Réutilise seulement ce que les sources autorisent (conditions d'utilisation, licence). Ne copie pas les textes complets : titre, date limite, courte description et lien vers la source officielle.
- Vérifie les bourses avant publication : les arnaques de « bourses payantes » existent. Ne liste jamais une bourse qui demande des frais.
- Garde la mention « vérifier sur le site officiel » (déjà dans le pied de page).

## Langues
L'interface existe en français, anglais, espagnol, portugais et arabe (sélecteur en haut à droite ; le choix est mémorisé, la langue du navigateur est détectée au premier passage). Le texte des offres reste dans la langue où tu l'écris. Pour traduire une offre, ajoute des colonnes facultatives au CSV : `summary_en`, `summary_es`, `summary_pt`, `summary_ar`, `field_en`…, `amount_en`… Si la colonne de la langue choisie est vide, le texte de base est affiché. Pour ajouter une langue, copie un bloc dans l'objet `L` de `index.html`.
