slug: ia-sur-l-appareil
title: IA sur l'appareil : définition et limites | OnDeviceAI
h1: L'IA sur l'appareil, expliquée avec un iPhone
description: L'IA sur l'appareil, ou IA locale, fait tourner le modèle sur votre iPhone au lieu d'un serveur. Ce que cela change pour vos données, et ses limites.
updated: 2026-12-11
related: guides/ai-without-internet, guides/run-llm-on-iphone, glossary, features/privacy-by-design
---
On parle d'IA sur l'appareil, ou d'IA locale, quand le modèle qui produit la réponse tourne sur l'appareil que vous tenez en main. L'inverse est l'IA dans le nuage : votre question part vers un serveur, qui calcule et renvoie la réponse.

## La différence, concrètement

Avec un service en ligne, votre texte fait un aller-retour. Il traverse le réseau, il est traité sur des machines que vous ne voyez pas, selon des règles de conservation que vous devez lire pour les connaître.

Avec une IA locale, le trajet est plus court : de votre clavier à la mémoire de votre iPhone. La puce fait le calcul, l'écran affiche le résultat. Il n'y a personne d'autre dans la boucle.

## Ce que cela change pour vous

- **La confidentialité.** Ce que vous écrivez ne quitte pas l'appareil. Il n'y a rien à collecter, donc pas de compte à créer. Voir [ce qui reste sur votre iPhone](page:features/privacy-by-design).
- **La connexion.** Le modèle étant sur place, il répond [sans internet](page:guides/ai-without-internet).
- **Le coût.** Pas de serveur à payer pour chaque réponse. OnDeviceAI est gratuite.

## Ce que cela coûte en échange

L'honnêteté oblige à le dire : un iPhone n'est pas un centre de données.

- **Des modèles plus petits.** Ceux qui tiennent dans un téléphone pèsent de {{smallest_live_download}} à {{largest_live_download}} dans notre liste. Ils se trompent plus souvent que les grands modèles en ligne, surtout sur le raisonnement.
- **Pas d'accès au web.** Le modèle ne sait que ce qu'il a appris. Il ignore l'actualité.
- **La mémoire commande.** Un modèle doit tenir dans la mémoire vive de l'appareil. C'est pourquoi tous les modèles ne tournent pas sur tous les iPhone : le guide sur [la mémoire des iPhone](page:guides/iphone-ram) fait le point.
- **La batterie et la chaleur.** Faire tourner un modèle sollicite la puce. Nous n'avons pas mesuré la consommation, nous ne donnons donc pas de chiffre.

## Deux façons de le faire sur iPhone

La première est Apple Intelligence : sur les [appareils compatibles](page:guides/apple-intelligence-supported-devices), Apple fournit un modèle intégré au système.

La seconde consiste à télécharger un modèle ouvert, publié par un éditeur comme Meta, Alibaba, Google ou Hugging Face, et à le faire tourner avec MLX, la bibliothèque de calcul d'Apple. OnDeviceAI propose les deux : Apple Intelligence quand l'appareil l'a, et {{models_live}} modèles ouverts à télécharger. Le guide [faire tourner un LLM sur iPhone](page:guides/run-llm-on-iphone) montre les étapes.

## Comment vérifier qu'une IA est vraiment locale

Deux tests simples. Passez en mode avion et posez une question : si la réponse arrive, le calcul se fait sur l'appareil. Puis regardez la fiche de l'app sur l'App Store, section confidentialité : elle indique les données que le développeur déclare collecter.

Les mots de ce domaine, de LLM à quantification, sont définis dans le [glossaire](page:glossary).

?? IA sur l'appareil et IA locale, est-ce la même chose ?
Oui. « Sur l'appareil » traduit l'anglais « on-device ». « IA locale » dit la même chose : le calcul se fait là où vous êtes.

?? Une IA locale apprend-elle de mes conversations ?
Dans OnDeviceAI, non. Les conversations sont enregistrées sur l'appareil pour que vous puissiez les rouvrir, et ne servent à entraîner aucun modèle.
