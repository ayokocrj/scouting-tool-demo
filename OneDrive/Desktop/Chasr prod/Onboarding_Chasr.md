# 🚀 Onboarding Mission Chasr - Checklist de Démarrage

Ce document rassemble tous les prérequis techniques et administratifs nécessaires pour débuter le **Mois 1** de la mission "Fractional AI Engineering" avec Chasr dans des conditions optimales.

## 1. Administratif & Facturation
- [ ] **Signature du Contrat (MSA)** : Le document `Service_Agreement_Chasr.pdf` doit être signé par Matthias et retourné.
- [ ] **Paiement de l'Acompte** : Règlement des 1 250 € HT via le lien Revolut intégré à la facture (`Facture_Acompte_Chasr.pdf`).
- [ ] **Dossier Oxford** : Conserver ces deux documents précieusement pour ta *Financial Declaration* du MSc.

## 2. Accès Clients & Clés API (À demander à Matthias)
Afin de ne pas impacter ta propre facturation (comme stipulé dans la clause *Infrastructure & Third-Party Costs*), Chasr doit te fournir :
- [ ] **Clé API Gemini (Google AI Studio / Vertex AI)** : Indispensable pour l'analyse Créa & Scripting.
- [ ] **Accès Notion** : Invitation en tant qu'administrateur/guest sur leur espace Notion (ou création d'un espace partagé) pour la gouvernance et le pipeline de contenu.
- [ ] **Accès aux Workflows existants** : Tout compte ou outil actuellement utilisé pour générer les scripts/vidéos (Trendtrack, etc.).

## 3. Ton Infrastructure Technique (À configurer)
C'est ici que tu vas opérer ta magie d'ingénierie :
- [ ] **Déploiement du VPS (Hostinger)** : 
  - [ ] Provisionner un serveur VPS KVM (ex: KVM 2).
  - [ ] Sécuriser le serveur (SSH keys, UFW firewall).
- [ ] **Environnement d'Orchestration** :
  - [ ] Installer Docker & Docker Compose.
  - [ ] Déployer l'instance **n8n** en self-hosted.
  - [ ] Configurer les webhooks et les certificats SSL (Traefik / Nginx Proxy Manager).
- [ ] **Repository Code/Prompts** : Initialiser un repo Git privé pour versionner l'architecture de tes prompts Gemini et les fichiers JSON de tes workflows n8n.

## 4. Roadmap Semaine 1 (Audit & Cartographie)
Dès que les points 1, 2 et 3 sont cochés, tu peux attaquer le plan de match :
- [ ] Analyser la méthode actuelle de création de scripts de Chasr.
- [ ] Identifier les points de friction et les tâches répétitives.
- [ ] Créer le "Kanban" de suivi sur Notion pour donner de la visibilité à Matthias.
- [ ] Rédiger le document d'architecture de la V1 du pipeline automatisé.

---
> **💡 Conseil de Pro (Fractional Exec)** : Ne commence *aucun* développement technique (n8n/Gemini) avant d'avoir l'acompte et les clés API du client. Utilise ce temps de battement pour monter ton VPS en béton armé.
