slug: mlx-et-gguf
title: MLX et GGUF sur iPhone : deux formats de modèle | OnDeviceAI
h1: Quel format de modèle tourne sur un iPhone ?
description: MLX et GGUF sont deux façons de préparer un modèle de langage pour un appareil. Ce que chacun désigne, et le format qu'utilise OnDeviceAI sur iPhone.
updated: 2026-12-11
related: glossary, guides/run-llm-on-iphone, features/model-library, guides/model-licenses
---
Quand un éditeur publie un modèle de langage, il fournit des poids, c'est-à-dire les nombres appris pendant l'entraînement. Pour les faire tourner sur un téléphone, il faut les convertir dans un format qu'un moteur sait lire. Deux noms reviennent sans cesse : MLX et GGUF.

## MLX

MLX est une bibliothèque de calcul écrite par Apple pour ses propres puces. Elle tire parti de la mémoire unifiée des iPhone, iPad et Mac, où le processeur et la puce graphique partagent le même espace. Un « modèle MLX » est un modèle dont les poids ont été convertis pour elle, en général rangés dans des fichiers safetensors accompagnés de fichiers de configuration.

Sur Hugging Face, la plupart de ces conversions sont publiées par la communauté MLX. Ce sont elles qu'OnDeviceAI télécharge.

## GGUF

GGUF est un format de fichier né autour du projet llama.cpp. Un fichier unique contient les poids et ce qu'il faut pour les lire. Il est très répandu parce que llama.cpp tourne sur beaucoup de systèmes.

## La quantification, commune aux deux

Dans les deux cas, les poids sont presque toujours quantifiés : chaque nombre est stocké avec moins de bits que dans le modèle d'origine. Le fichier devient plus petit et tient dans la mémoire d'un téléphone, au prix d'une légère perte de précision. Tous les modèles de notre catalogue sont des conversions en 4 bits. Le [glossaire](page:glossary) revient sur ce terme.

## Ce qu'utilise OnDeviceAI

L'app fait tourner des conversions MLX, et uniquement celles de sa propre liste : {{models_live}} modèles dans la version {{live_version}}, soit {{live_models_list}}. Chacun a été essayé avant d'être proposé, et sa taille de téléchargement est affichée.

L'app n'importe pas de fichier GGUF, ni de modèle pris ailleurs. C'est un choix : une liste courte et vérifiée, où l'app sait dire ce que votre appareil peut charger, plutôt qu'un sélecteur de fichiers où tout peut arriver. Si vous cherchez à charger vos propres fichiers, ce n'est pas l'outil qu'il vous faut.

## Lequel est le plus rapide ?

Nous ne le savons pas, et nous ne l'affirmerons pas. Nous n'avons pas comparé les deux moteurs sur un même iPhone. Les vitesses que nous citons sur les pages modèle viennent de mesures faites avec MLX, par nous sur un Mac ou par d'autres sur des iPhone nommés, avec leur source. Les chiffres publiés pour d'autres moteurs ne se mettent pas sur la même ligne : nous les avons lus, pas repris.

## Faut-il s'en soucier ?

Pour utiliser l'app, non. Vous choisissez un modèle dans la [bibliothèque](page:features/model-library), vous le téléchargez, vous écrivez. Le format reste sous le capot. Il devient utile à connaître si vous lisez la page d'un modèle sur Hugging Face et que vous vous demandez pourquoi il existe en plusieurs versions : ce sont des conversions du même modèle pour des moteurs différents.

Pour vous lancer, suivez le guide [faire tourner un LLM sur iPhone](page:guides/run-llm-on-iphone), ou parcourez [les modèles](page:models).

?? Puis-je ouvrir un fichier GGUF dans OnDeviceAI ?
Non. L'app ne charge que les modèles MLX de sa liste.

?? MLX fonctionne-t-il sur tous les iPhone ?
OnDeviceAI demande iOS 26. Au-delà, c'est la mémoire de l'appareil qui décide des modèles possibles : voir [ce que votre iPhone peut faire tourner](page:devices/iphone).
