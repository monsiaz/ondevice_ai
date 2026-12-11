slug: llm-sur-iphone
title: Faire tourner un LLM sur iPhone, en local | OnDeviceAI
h1: Un modèle de langage sur votre iPhone, étape par étape
description: Comment installer et utiliser un LLM local sur iPhone : la version d'iOS requise, la mémoire nécessaire, le téléchargement du modèle et la première question.
updated: 2026-12-11
related: guides/best-llm-for-iphone, guides/iphone-ram, features/model-library, devices/iphone
---
Un LLM, ou grand modèle de langage, est le programme qui écrit les réponses d'un assistant. On le croit réservé aux centres de données. Les plus petits tiennent pourtant dans la mémoire d'un iPhone et y tournent sans connexion. Voici comment en installer un avec OnDeviceAI.

## Ce qu'il vous faut

- Un iPhone ou un iPad sous iOS 26 ou iPadOS 26.
- De la place libre pour le modèle. La taille de chaque téléchargement est affichée avant de commencer : de {{smallest_live_download}} à {{largest_live_download}} dans la version {{live_version}}.
- Assez de mémoire vive. C'est elle qui décide, bien plus que la puce. Le guide sur [la mémoire des iPhone](page:guides/iphone-ram) donne la valeur de chaque appareil.

L'app est gratuite et ne demande pas de compte.

## Si votre iPhone a Apple Intelligence

Vous n'avez rien à télécharger. Sur un appareil compatible où Apple Intelligence est activé, OnDeviceAI utilise le modèle déjà présent dans le système et vous pouvez écrire tout de suite. La liste des [appareils compatibles avec Apple Intelligence](page:guides/apple-intelligence-supported-devices) vous dira si c'est votre cas.

## Télécharger un modèle ouvert

1. Ouvrez l'app. Sur l'écran de discussion, touchez le nom du modèle, en haut.
2. Choisissez Gérer les modèles. L'app propose {{models_live}} modèles : {{live_models_list}}.
3. Regardez celui que l'app recommande pour votre appareil. Elle signale aussi les modèles qui demandent plus de mémoire que votre iPhone n'en a.
4. Touchez Télécharger. Les fichiers viennent de Hugging Face, la plateforme où les éditeurs publient leurs modèles. Préférez le Wi-Fi, certains modèles sont lourds.
5. Quand le téléchargement est terminé, touchez Utiliser.

C'est le seul moment où l'app se sert du réseau.

## Poser la première question

Revenez à la discussion et écrivez. La réponse s'affiche au fur et à mesure que le modèle l'écrit, et vous pouvez l'arrêter en cours de route. Le modèle tourne avec MLX, la bibliothèque de calcul d'Apple pour ses propres puces. Rien ne quitte l'appareil : vous pouvez couper le Wi-Fi et les données mobiles, la discussion continue.

Pour commencer, un petit modèle suffit. [Llama 3.2 1B](page:models/llama-3-2-1b) pèse {{size:llama-3-2-1b}} et demande {{memory:llama-3-2-1b}} de mémoire. [Qwen3 1.7B](page:models/qwen3-1-7b) pèse {{size:qwen3-1-7b}}. Si vous hésitez, le guide pour [choisir un modèle](page:guides/best-llm-for-iphone) détaille les critères.

## Ce qu'il faut savoir avant de s'y fier

Un modèle de cette taille se trompe plus souvent qu'un grand modèle hébergé sur un serveur. Il peut affirmer une chose fausse avec assurance. Vérifiez ce qui compte. Un appui long sur une réponse permet de la signaler au développeur par e-mail.

Chaque modèle ne lit qu'une quantité limitée de texte à la fois. Quand une conversation devient trop longue, l'app le dit : ouvrez-en une nouvelle, l'ancienne reste dans l'historique.

?? Faut-il une connexion pour utiliser un LLM sur iPhone ?
Seulement pour télécharger le modèle. Ensuite, la discussion fonctionne [sans internet](page:guides/ai-without-internet), en avion par exemple.

?? Puis-je installer plusieurs modèles ?
Oui, tant que vous avez la place. Vous passez de l'un à l'autre depuis le menu du modèle, et vous pouvez en supprimer un à tout moment pour libérer du stockage.

?? Mon iPhone est-il assez récent ?
Il doit accepter iOS 26. Pour savoir quels modèles il peut faire tourner, consultez la page [ce que votre iPhone peut faire tourner](page:devices/iphone).
