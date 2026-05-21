# 🗄️ Structure du CRM Notion (Chasr AI Pipeline)

Ce document est ton "Plan de Construction" pour recréer le CRM dans l'espace Notion de Matthias.
Le CRM repose sur **4 Bases de Données (Databases)** interconnectées via la propriété "Relation".

---

## 1. Database : 🏢 Clients & Briefs
*Objectif : Stocker la connaissance des produits et le ciblage psychographique.*

| Nom de la Colonne | Type de Propriété | Description |
| :--- | :--- | :--- |
| **Nom du Produit** | Title | Nom du produit ou de l'offre (Ex: "Skincare Sérum X"). |
| **Client** | Select | Le nom de la marque. |
| **ICP (Persona)** | Text | Qui achète ça ? (Ex: Femmes 25-35, problèmes de peau sèche). |
| **Bénéfices Clés** | Multi-Select | Les features à pousser. |
| **Scripts Associés** | Relation | *Relation avec la Database 3 (Scripts).* |

---

## 2. Database : 📈 Trendtrack (Trends & Angles)
*Objectif : Référencer les musiques, formats et hooks viraux sourcés.*

| Nom de la Colonne | Type de Propriété | Description |
| :--- | :--- | :--- |
| **Nom de la Trend** | Title | Nom reconnaissable (Ex: "POV: Quand tu réalises..."). |
| **Biais Cognitif** | Select | Le levier IA (FOMO, Negativity Bias, Relatability...). |
| **Audio Link** | URL | Lien TikTok / Insta de l'audio. |
| **Hook Structure** | Text | La formule textuelle du Hook. |
| **Scripts Générés** | Relation | *Relation avec la Database 3 (Scripts).* |

---

## 3. Database : 🎬 Scripts (Le Kanban Central)
*Objectif : La table principale où n8n pousse les résultats de l'IA et où Matthias valide.*

| Nom de la Colonne | Type de Propriété | Description |
| :--- | :--- | :--- |
| **Titre du Script** | Title | Ex: "Sérum X - Negativity Bias". |
| **Statut (Kanban)** | Status | `1. IA Drafted` ➔ `2. Needs Human Review` ➔ `3. Approved` ➔ `4. In Production`. |
| **Brief Produit** | Relation | *Relation vers Database 1.* |
| **Trend Utilisée** | Relation | *Relation vers Database 2.* |
| **Score IA (Critic)**| Number | Le score sur 100 donné par le Validator Agent. |
| **Contenu du Script** | Text (ou Page) | Le script entier (Visuel / Audio). |
| **Feedbacks Log** | Relation | *Relation vers Database 4.* |

---

## 4. Database : 🛡️ Validation Logs (Feedback Loop)
*Objectif : Garder un historique des corrections pour fine-tuner Gemini dans le futur.*

| Nom de la Colonne | Type de Propriété | Description |
| :--- | :--- | :--- |
| **Review ID** | Title | Identifiant unique généré par n8n. |
| **Script Evalué** | Relation | *Relation vers Database 3.* |
| **Evaluateur** | Select | "Gemini Critic Agent" ou "Matthias (Humain)". |
| **Commentaire** | Text | Ce qui n'allait pas (Ex: "Le hook était trop commercial"). |
| **Décision** | Checkbox | Approuvé ou Rejeté. |

---

## 🚀 Comment l'implémenter en 10 minutes :
1. Crée une nouvelle page Notion "Chasr AI Content OS".
2. Tape `/database inline` 4 fois pour créer les 4 tables.
3. Renomme les colonnes exactement comme indiqué ci-dessus.
4. Dans la colonne "Relation", choisis l'autre base de données pour lier le Brief au Script, et la Trend au Script.
5. Crée une vue **Board (Kanban)** sur la Database 3 (Scripts) groupée par "Statut". C'est l'écran principal de Matthias.
