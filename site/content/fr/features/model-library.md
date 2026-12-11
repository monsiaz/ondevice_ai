slug: bibliotheque-de-modeles
title: Modèles d'IA : ce que votre iPhone peut lancer | OnDeviceAI
h1: Choisissez un modèle à la mesure de votre appareil
description: OnDeviceAI {{live_version}} propose {{models_live}} modèles ouverts, affiche la taille de chaque téléchargement et signale ceux qui demandent plus de mémoire que votre iPhone.
updated: 2026-12-11
related: features/apple-intelligence, features/offline, guides/best-llm-for-iphone, guides/run-llm-on-iphone
---
Un modèle ouvert, c'est un fichier de quelques centaines de mégaoctets à quelques gigaoctets. Qu'il tourne bien ou non tient surtout à une chose : la mémoire de votre iPhone. L'écran Modèles de l'app est construit autour de cette question.

## Ce que l'écran vous dit

- La taille de chaque modèle, avant le téléchargement.
- Les modèles qui demandent plus de mémoire que votre appareil n'en a. L'app les signale plutôt que de vous laisser le découvrir à vos dépens.
- Le modèle qu'elle recommande pour votre appareil.

## Les modèles de la version {{live_version}}

La version {{live_version}} propose {{models_live}} modèles : {{live_models_list}}. Les téléchargements vont de {{smallest_live_download}} à {{largest_live_download}}.

{{table:live_models}}

Chacun vient de la page de son éditeur sur Hugging Face et garde sa propre licence. La [rubrique Modèles](page:models) de ce site consacre une page à chaque modèle : sa taille, la mémoire qu'il demande, sa licence et les appareils qui le font tourner.

## Télécharger, utiliser, supprimer

1. Ouvrez le menu des modèles sur l'écran de discussion et choisissez Gérer les modèles.
2. Touchez Télécharger à côté d'un modèle. Vous pouvez annuler en cours de route.
3. Une fois le téléchargement terminé, touchez Utiliser.

Vous pouvez garder plusieurs modèles et passer de l'un à l'autre, ou en supprimer un pour récupérer de la place. Un modèle supprimé se télécharge à nouveau plus tard.

## Comment choisir

Les petits modèles répondent plus vite et conviennent aux appareils anciens ; les plus gros se trompent moins sur les questions qui demandent du raisonnement. Dans le doute, prenez celui que l'app recommande. Le guide [Quel modèle télécharger ?](page:guides/best-llm-for-iphone) les compare avec les chiffres de notre catalogue.

## La limite

La liste est la nôtre : l'app fait tourner les modèles de son catalogue, pas n'importe quel fichier trouvé sur internet. Et la mémoire demandée par un modèle est une règle calculée à partir de mesures faites sur un Mac, avec une marge, pas un essai sur chaque iPhone. Un modèle annoncé comme compatible doit tourner ; sur un appareil tout juste à la limite, il peut rester lent ou s'arrêter quand d'autres apps occupent la mémoire.

> Les chiffres des modèles ont été mesurés le {{benchmark_day}}. La méthode est décrite dans le [dossier de données du dépôt](https://github.com/monsiaz/ondevice_ai/blob/main/data/README.md).
