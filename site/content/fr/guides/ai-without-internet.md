slug: ia-sans-internet
title: IA sans internet : ce qui marche hors ligne | OnDeviceAI
h1: Utiliser un assistant d'IA sans connexion
description: Une IA sans internet existe : le modèle est stocké sur l'iPhone et y écrit ses réponses. Ce qui fonctionne hors ligne, ce qui demande encore le réseau.
updated: 2026-12-11
related: features/offline, guides/what-is-on-device-ai, guides/run-llm-on-iphone, guides/private-ai-no-account
---
La plupart des assistants d'IA envoient votre question à un serveur, qui calcule la réponse et la renvoie. Sans réseau, ils ne répondent plus. Une IA peut pourtant fonctionner sans internet, à une condition : que le modèle soit sur l'appareil. C'est ce que fait OnDeviceAI sur iPhone et iPad.

## Comment c'est possible

Un modèle de langage est un gros fichier de nombres. Pour répondre, il faut le charger en mémoire et faire tourner le calcul. Un iPhone récent en est capable avec les petits modèles : la puce calcule, la mémoire contient le modèle, et aucun serveur n'intervient. Le guide [l'IA sur l'appareil](page:guides/what-is-on-device-ai) explique le principe plus en détail.

## Ce qui fonctionne hors ligne

Une fois un modèle sur votre appareil, tout le reste se passe sans connexion :

- poser une question et lire la réponse, qui s'affiche au fil de l'écriture ;
- rouvrir une ancienne conversation et chercher dans l'historique ;
- changer de modèle parmi ceux déjà téléchargés ;
- régler vos instructions personnalisées et le thème.

Mode avion, tunnel, zone blanche : la discussion continue. Vous pouvez le vérifier vous-même en coupant le Wi-Fi et les données mobiles.

## Ce qui demande le réseau

Une seule chose : télécharger un modèle. Les fichiers viennent de Hugging Face, et pèsent de {{smallest_live_download}} à {{largest_live_download}} selon le modèle. Faites-le avant de partir, de préférence en Wi-Fi.

Sur un [appareil compatible avec Apple Intelligence](page:guides/apple-intelligence-supported-devices), vous pouvez aussi utiliser le modèle intégré par Apple, sans aucun téléchargement dans l'app.

## Les limites à connaître

Un modèle hors ligne ne sait que ce qu'il a appris pendant son entraînement. Il ne consulte pas le web : pas de météo, pas d'actualité, pas de prix du jour. Si vous lui demandez un fait récent, il peut répondre quand même, et se tromper.

Il est aussi plus petit que les modèles des grands services en ligne. Il rend service pour écrire, reformuler, expliquer, traduire. Il se trompe plus souvent sur les calculs et les raisonnements longs. Vérifiez ce qui compte.

## Préparer un trajet sans réseau

1. Installez l'app et ouvrez Gérer les modèles depuis le menu du modèle.
2. Téléchargez le modèle que l'app recommande pour votre appareil. [Llama 3.2 1B](page:models/llama-3-2-1b), par exemple, pèse {{size:llama-3-2-1b}}.
3. Touchez Utiliser, puis posez une question pour vérifier que tout marche.
4. Passez en mode avion et recommencez. Si la réponse arrive, vous êtes prêt.

?? Existe-t-il une IA gratuite sans internet ?
OnDeviceAI est gratuite, et les modèles qu'elle propose se téléchargent sans frais. Chaque modèle garde la licence de son éditeur, expliquée dans le guide sur [les licences des modèles](page:guides/model-licenses).

?? L'app se connecte-t-elle en cachette ?
Non. Elle n'a ni serveur, ni compte, ni mesure d'audience. Le réseau sert uniquement à télécharger un modèle quand vous le demandez. La page [fonctionne hors ligne](page:features/offline) le détaille.

?? Quels appareils peuvent le faire ?
Ceux qui acceptent iOS 26 ou iPadOS 26. La page [ce que votre iPhone peut faire tourner](page:devices/iphone) indique les modèles possibles pour chacun.
