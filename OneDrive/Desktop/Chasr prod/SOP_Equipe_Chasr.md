# 📘 SOP (Standard Operating Procedure) : Utilisateur Chasr

Bienvenue dans le "Chasr AI Content OS". Ce document explique comment utiliser simplement le pipeline de production automatisé de scripts UGC. 

**Public cible :** Matthias (CEO) et l'équipe créative de Chasr.
**Objectif :** Transformer un besoin client en un script prêt à tourner en 5 minutes.

---

## Étape 1 : Soumettre un Brief Client (La graine)
*Outil : Tally Form*

1. Ouvrez le lien du formulaire Tally interne (Fourni dans l'onboarding).
2. Entrez le **Nom du Client** et le **Nom du Produit**.
3. Définissez l'**ICP** (Cible) avec des mots simples : *ex: Jeunes mamans débordées*.
4. Listez les 2-3 **bénéfices principaux** du produit.
5. Cliquez sur **Submit**. 
*Le système va instantanément créer une entrée dans la Database "Briefs" du CRM Notion.*

## Étape 2 : Lancer l'Analyse d'une Trend (L'étincelle)
*Outil : Trendtrack ➔ n8n*

1. Lors de votre veille sur TikTok/Reels, copiez le lien de la trend ou de l'audio repéré.
2. Déposez-le dans le trigger prévu à cet effet (Slack ou Formulaire).
3. **Magie IA en cours (1 à 2 minutes)** : 
   - L'Agent Analyste va extraire le biais psychologique.
   - L'Agent Rédacteur va croiser cette trend avec le brief de l'Étape 1.
   - L'Agent Critique va noter le script sur 100.

## Étape 3 : Validation Humaine (Le contrôle qualité)
*Outil : Notion CRM (Tableau Kanban)*

1. Ouvrez votre tableau Notion **"Scripts"**.
2. Allez dans la colonne **"2. Needs Human Review"**.
   *(Note : Tous les scripts ici ont déjà obtenu >85/100 par l'Agent Critique de l'IA).*
3. Ouvrez la carte du script généré :
   - Lisez la proposition visuelle et audio.
   - Regardez le "Feedback de l'IA" pour comprendre ses choix cognitifs.
4. **Action :**
   - Si parfait ➔ Déplacez la carte vers **"3. Approved"**.
   - Si besoin de retouches ➔ Écrivez un commentaire taguant Caryl (ou modifiez le texte directement) et laissez-le dans la colonne.

## Étape 4 : Production (Action !)
1. Une fois dans la colonne **"Approved"**, partagez l'URL publique de la page Notion au créateur UGC assigné.
2. Le créateur a directement la structure visuelle, l'audio et les consignes de acting.
3. Une fois la vidéo tournée, déplacez la carte dans **"4. In Production"**.

---
*Fin de procédure. Pour toute assistance technique ou modification du comportement des agents, contactez l'ingénieur IA.*
