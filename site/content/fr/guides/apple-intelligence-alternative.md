slug: alternative-apple-intelligence
title: Alternative à Apple Intelligence sur iPhone | OnDeviceAI
h1: Un assistant privé sur un iPhone sans Apple Intelligence
description: Votre iPhone n'est pas compatible avec Apple Intelligence ? Il peut faire tourner un modèle de langage ouvert, en local et sans compte. Voici lesquels.
updated: 2026-12-11
related: guides/apple-intelligence-supported-devices, devices/iphone-15-and-14, guides/run-llm-on-iphone, models
---
Apple Intelligence demande un appareil récent. Si le vôtre n'est pas dans [la liste des appareils compatibles](page:guides/apple-intelligence-supported-devices), ou si Apple Intelligence n'y est pas disponible, vous n'êtes pas privé d'assistant local pour autant. Un iPhone sous iOS 26 peut faire tourner un modèle de langage ouvert, sur l'appareil lui-même.

## Ce que cette alternative remplace, et ce qu'elle ne remplace pas

Soyons précis. Apple Intelligence est intégré au système et aux apps d'Apple. Une app tierce ne peut pas reproduire cela.

Ce qu'OnDeviceAI vous donne, c'est la partie discussion : vous posez une question, un modèle répond, et tout se passe sur votre iPhone. Reformuler un message, résumer un texte que vous collez, expliquer une notion, traduire une phrase, écrire un bout de code. Pas de compte, pas de serveur.

## Les modèles qui tournent sans Apple Intelligence

L'app propose {{models_live}} modèles ouverts à télécharger : {{live_models_list}}. Lesquels tiennent sur votre appareil dépend de sa mémoire.

Les iPhone 15, 15 Plus, 14, 14 Plus, 14 Pro et 14 Pro Max ont tous la même quantité de mémoire. Ils chargent les modèles légers, comme [Llama 3.2 1B](page:models/llama-3-2-1b), qui demande {{memory:llama-3-2-1b}}, ou [Qwen3 1.7B](page:models/qwen3-1-7b), qui demande {{memory:qwen3-1-7b}}. La page [iPhone 15 et iPhone 14](page:devices/iphone-15-and-14) donne la liste complète. Pour un iPad, voyez [ce que votre iPad peut faire tourner](page:devices/ipad).

L'app vous évite de chercher : elle signale les modèles trop lourds pour votre appareil et indique celui qu'elle recommande.

## Comment s'y prendre

1. Installez OnDeviceAI. L'app est gratuite.
2. Sur l'écran de discussion, touchez le nom du modèle, puis Gérer les modèles.
3. Téléchargez le modèle recommandé, puis touchez Utiliser.

Le guide [faire tourner un LLM sur iPhone](page:guides/run-llm-on-iphone) détaille chaque étape.

## À quoi s'attendre

Un modèle léger répond correctement aux demandes simples et se trompe plus souvent sur les questions qui demandent du raisonnement. Les réponses peuvent être fausses : vérifiez ce qui compte. Nous n'avons aucune mesure de vitesse pour ces iPhone, ni relevée par nous ni publiée par d'autres avec une méthode comparable. Nous ne donnons donc pas de chiffre.

## Apple Intelligence n'est pas disponible chez vous

La compatibilité de l'appareil n'est qu'une des conditions. Apple précise les autres, dont les langues et les régions, sur [sa page d'assistance](https://support.apple.com/en-us/121115). Nous n'avons pas vérifié ces conditions pays par pays, et nous préférons vous renvoyer à la source. Un modèle téléchargé, lui, ne dépend que de la mémoire de votre appareil.

?? Un modèle ouvert vaut-il Apple Intelligence ?
Ce sont deux choses différentes. Apple Intelligence est lié au système ; un modèle ouvert vit dans l'app et ne sert qu'à la discussion. Nous n'avons pas comparé la qualité de leurs réponses.

?? Mes conversations sont-elles envoyées quelque part ?
Non. Les réponses sont produites sur l'appareil et l'historique y reste. Le détail est dans [ce qui reste sur votre iPhone](page:features/privacy-by-design).
