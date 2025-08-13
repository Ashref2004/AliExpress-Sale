# 🛍️ AliExpress-Sale Telegram Bot

**Développé par Achraf Mehloul** – un développeur expérimenté spécialisé dans la création de bots Telegram complexes et performants.

Un bot Telegram avancé conçu pour fournir les meilleures offres et promotions sur AliExpress, avec un système intelligent de notifications et une interface utilisateur intuitive.

## 🚀 Fonctionnalités clés

- **Alertes en temps réel** sur les promotions et réductions.
- **Recherche de produits** par nom ou catégorie.
- **Navigation facile** avec des boutons interactifs.
- **Notifications programmées** pour ne jamais manquer une offre.
- **Gestion des liens affiliés** pour maximiser les profits.
- **Multilingue** (Français, Arabe, Anglais) pour une accessibilité globale.

## 🗂️ Structure du projet

```
AliExpress-Sale/
│
├── config.py              # Configuration du bot (token, clés API)
├── main.py                # Point d'entrée du bot
├── requirements.txt       # Dépendances Python
├── README.md              # Documentation
│
├── database/
│   ├── __init__.py
│   └── db.py              # Gestion de la base de données
│
├── handlers/
│   ├── __init__.py
│   ├── start.py           # Handler du démarrage du bot
│   ├── categories.py      # Gestion des catégories
│   ├── daily_deals.py     # Gestion des deals quotidiens
│   └── search.py          # Recherche de produits
│
├── keyboards/
│   ├── __init__.py
│   ├── default.py         # Claviers par défaut
│   └── inline.py          # Claviers inline pour navigation
│
├── services/
│   ├── __init__.py
│   ├── affiliate.py       # Gestion des liens affiliés
│   ├── aliexpress_api.py  # Interaction avec l'API AliExpress
│   └── scheduler.py       # Planification des notifications
│
└── images/                # Screenshots ou assets visuels

```

## 🛠️ Installation

1. Cloner le dépôt :

```bash
git clone https://github.com/Ashref2004/AliExpress-Sale.git
cd AliExpress-Sale
```

2. Installer les dépendances :

```bash
pip install -r requirements.txt
```

3. Créer un fichier `.env` avec votre token Telegram :

```env
BOT_TOKEN=your_telegram_bot_token
```

4. Lancer le bot :

```bash
python main.py
```

## 📱 Utilisation

- Envoyer `/start` pour démarrer le bot.
- Naviguer via les boutons pour explorer les catégories et promotions.
- Rechercher vos produits favoris.
- Activer les notifications pour ne manquer aucune offre.

## 👨‍💻 À propos du développeur

**Achraf Mehloul** est un expert en développement de bots Telegram avancés, avec une expérience significative dans la création de systèmes automatisés pour la gestion de données, notifications et interfaces interactives. Chaque projet est conçu avec soin pour allier performance, sécurité et expérience utilisateur optimale.

## 🤝 Contribution

Les contributions sont les bienvenues !

- Ouvrir une issue pour discuter des améliorations.
- Soumettre une pull request pour proposer des modifications.

## 📝 Licence

Ce projet est sous licence MIT.
