# Messages WhatsApp planifiés avec Python

Petit script qui envoie des messages WhatsApp personnalisés (avec le prénom du contact) à heures fixes, via WhatsApp Web et la bibliothèque `pywhatkit`.

## Fonctionnalités
- envoi automatique d'un message le matin (07:00) et le soir (20:00)
- personnalisation avec le prénom du contact (`{name}`)
- messages choisis au hasard parmi des modèles prédéfinis (`messages.json`)

> La génération des messages par ChatGPT n'est **pas** implémentée dans cette version : c'est une piste d'évolution (voir plus bas).

## Fichiers du projet
- `main.py` : script principal
- `messages.json` : modèles de messages du matin et du soir
- `contacts_example.json` : exemple de structure des contacts
- `requirements.txt` : bibliothèques nécessaires

## Installation
```bash
pip install -r requirements.txt
cp contacts_example.json contacts.json   # puis remplacez par vos contacts
python main.py
```

Il faut être connecté à WhatsApp Web dans votre navigateur par défaut. L'ordinateur doit rester allumé aux heures d'envoi.

## Confidentialité
- `contacts.json` et le journal généré par `pywhatkit` (`PyWhatKit_DB.txt`) contiennent des numéros de téléphone : ils sont exclus du dépôt via `.gitignore`. Ne les publiez jamais.

## Limites
- Il s'agit d'une automatisation de WhatsApp Web, pas de l'API officielle. Les conditions d'utilisation de WhatsApp interdisent les envois automatisés non sollicités : à réserver à un usage personnel, avec des proches qui sont d'accord.
- Pour un usage professionnel (clients, relances, rappels), il faut passer par la **WhatsApp Business Platform** (API officielle) et obtenir le consentement des destinataires.

## Pistes d'évolution
- Générer les messages avec une API d'IA, en gardant une validation humaine.
- Ajouter un mode « test » qui affiche les messages sans les envoyer.
- Migrer vers l'API officielle WhatsApp Business.
