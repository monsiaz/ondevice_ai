slug: memoire-des-iphone
title: Mémoire vive des iPhone, modèle par modèle | OnDeviceAI
h1: La mémoire de chaque iPhone, et ce qu'elle permet de faire tourner
description: Combien de mémoire vive a votre iPhone ? Le tableau modèle par modèle, les sources de chaque chiffre, et les modèles d'IA que cette mémoire peut charger.
updated: 2026-12-11
related: devices/iphone, guides/best-llm-for-iphone, guides/apple-intelligence-supported-devices, models
---
La mémoire vive est la donnée qui décide si un modèle de langage peut tourner sur un iPhone. Le modèle s'y charge en entier : s'il n'y tient pas, il ne démarre pas. C'est aussi elle qui sépare les iPhone compatibles avec Apple Intelligence des autres.

## Le tableau

{{table:iphone_memory}}

Le catalogue suit {{iphones_total}} iPhone, tous ceux qui acceptent iOS 26.

## D'où viennent ces chiffres

Apple ne publie pas la mémoire de ses iPhone. Elle n'apparaît ni sur les fiches techniques, ni dans Réglages. Les valeurs du tableau viennent donc d'ailleurs, et nous préférons dire d'où :

- l'encadré de la page Wikipedia de chaque modèle, et la [liste des modèles d'iPhone](https://en.wikipedia.org/wiki/List_of_iPhone_models) ;
- pour les modèles récents, des confirmations tirées de Xcode et publiées par MacRumors ;
- pour l'iPhone Duo, les fiches d'iFixit et d'everymac. Ce n'est pas un démontage de la puce mémoire : ce chiffre est le moins solide du tableau.

Si l'un d'eux s'avère faux, nous corrigerons le catalogue, et toutes les pages suivront.

## Ce que chaque palier permet

Chaque modèle du catalogue a une mémoire minimale. C'est une règle de prudence et non une mesure sur téléphone : 1,75 fois le pic de mémoire relevé sur un Mac, arrondi vers le haut. La marge laisse de la place à iOS et aux longues conversations.

Quelques repères parmi les modèles de la version {{live_version}} :

- [Llama 3.2 1B](page:models/llama-3-2-1b) demande {{memory:llama-3-2-1b}} ;
- [Qwen3 1.7B](page:models/qwen3-1-7b) demande {{memory:qwen3-1-7b}} ;
- [SmolLM3 3B](page:models/smollm3-3b) demande {{memory:smollm3-3b}} ;
- [Gemma 3n E2B](page:models/gemma-3n-e2b) demande {{memory:gemma-3n-e2b}}.

Comparez avec la ligne de votre iPhone. Les pages par appareil font le calcul pour vous : [iPhone 18 Pro](page:devices/iphone-18-pro), [iPhone 17 Pro](page:devices/iphone-17-pro), [iPhone 17](page:devices/iphone-17), [iPhone 16 Pro](page:devices/iphone-16-pro), [iPhone 16](page:devices/iphone-16), [iPhone 15 Pro](page:devices/iphone-15-pro), [iPhone 15 et iPhone 14](page:devices/iphone-15-and-14).

Dans l'app, vous n'avez pas à faire ce tri : elle signale les modèles qui demandent plus de mémoire que votre appareil n'en a.

## Mémoire et stockage, deux choses distinctes

Le stockage, c'est la place sur le disque, celle qu'affiche Réglages. Le modèle téléchargé y est rangé. La mémoire vive, c'est l'espace de travail, où le modèle est chargé le temps de répondre. Un iPhone peut avoir beaucoup de stockage et trop peu de mémoire pour un modèle donné.

?? Peut-on connaître la mémoire de son iPhone dans Réglages ?
Non. iOS n'affiche que le stockage. Repérez le nom de votre modèle dans Réglages, Général, Informations, puis cherchez-le dans le tableau.

?? Pourquoi la mémoire compte-t-elle plus que la puce ?
La puce joue sur la vitesse. La mémoire décide si le modèle peut se charger. Un modèle trop gros pour la mémoire ne tourne pas, quelle que soit la puce.

?? Et les iPad ?
Le principe est le même. Voyez [ce que votre iPad peut faire tourner](page:devices/ipad).
