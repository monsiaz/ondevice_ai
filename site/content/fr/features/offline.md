slug: hors-ligne
title: Chat IA hors ligne sur iPhone, sans connexion | OnDeviceAI
h1: En avion, dans le métro, partout
description: OnDeviceAI répond sans connexion dès qu'un modèle est sur votre iPhone. Le réseau ne sert qu'à une chose : télécharger le modèle que vous avez demandé.
updated: 2026-12-11
related: features/privacy-by-design, features/model-library, guides/ai-without-internet, guides/run-llm-on-iphone
---
La plupart des assistants envoient chaque question à un centre de données et attendent que la réponse revienne. OnDeviceAI fait le travail sur l'iPhone. Une fois le modèle sur l'appareil, l'app répond sans Wi-Fi et sans réseau mobile.

## Ce qui marche sans connexion

Tout ce qui se passe dans une conversation :

- poser une question et lire la réponse à mesure qu'elle s'écrit
- arrêter une réponse en cours, copier un message
- rouvrir une ancienne conversation depuis l'historique et y faire une recherche
- modifier vos instructions personnalisées ou l'apparence de l'app

Le mode Avion n'y change rien. Le modèle, vos conversations et vos réglages sont tous stockés sur l'appareil.

## Le seul moment où l'app se connecte

L'app utilise le réseau pour télécharger un modèle depuis Hugging Face, et seulement après que vous avez touché Télécharger. La taille du fichier s'affiche avant de commencer : de {{smallest_live_download}} à {{largest_live_download}} pour les {{models_live}} modèles de la version {{live_version}}. Le téléchargement terminé, vous pouvez couper la connexion pour de bon.

Sur un appareil compatible avec Apple Intelligence, et si Apple Intelligence est activé, il n'y a rien à télécharger dans l'app : elle utilise le modèle qu'Apple a intégré au système.

## Avant de partir

1. Chez vous, en Wi-Fi, ouvrez le menu des modèles sur l'écran de discussion et choisissez Gérer les modèles.
2. Téléchargez le modèle voulu, puis touchez Utiliser.
3. Envoyez un message pour vérifier qu'il répond.

Un vol ou un week-end sans réseau ne demandent pas d'autre préparation.

## Ce que l'app ne fait pas

Un modèle qui tourne hors ligne sait ce qu'il a appris pendant son entraînement, et rien de plus récent. Il ne peut pas aller chercher l'actualité du jour, un prix ou un horaire, et l'app n'a pas de recherche sur le web. Un modèle de langage peut aussi se tromper : vérifiez ce qui compte.

Il faut aussi la connexion une première fois. Un iPhone sans Apple Intelligence et sans modèle téléchargé ne peut pas répondre : faites le téléchargement avant d'en avoir besoin. Le [guide de l'IA sans internet](page:guides/ai-without-internet) entre dans le détail.
