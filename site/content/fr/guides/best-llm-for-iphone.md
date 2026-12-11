slug: meilleur-llm-pour-iphone
title: Meilleur LLM local pour iPhone : comment choisir | OnDeviceAI
h1: Quel modèle télécharger sur votre iPhone ?
description: Le meilleur LLM pour un iPhone dépend de sa mémoire. Nos critères : taille du téléchargement, mémoire minimale, note de qualité et licence de chaque modèle.
updated: 2026-12-11
related: models, guides/iphone-ram, guides/model-licenses, features/model-library
---
Il n'existe pas de meilleur modèle dans l'absolu. Il existe le modèle le plus capable que votre iPhone peut faire tourner sans peiner. Ici, « meilleur » veut dire une chose précise : le mieux placé selon les critères de notre catalogue, relevés le {{benchmark_day}}. Nous n'avons pas d'autre prétention.

## Premier critère : la mémoire de votre appareil

Un modèle se charge entier en mémoire vive. S'il n'y tient pas, il ne démarre pas, ou iOS ferme l'app. Chaque modèle a donc une mémoire minimale. Chez nous, c'est une règle et non une mesure faite sur téléphone : 1,75 fois le pic de mémoire relevé sur un Mac, arrondi vers le haut. La marge laisse de la place au système et aux longues conversations.

Commencez donc par connaître [la mémoire de votre iPhone](page:guides/iphone-ram). L'app fait ce tri pour vous : elle signale les modèles trop lourds et indique celui qu'elle recommande pour votre appareil.

## Deuxième critère : la taille du téléchargement

Elle va de {{smallest_live_download}} à {{largest_live_download}} parmi les {{models_live}} modèles de la version {{live_version}}. Un modèle plus lourd répond en général mieux, mais il occupe votre stockage et il écrit plus lentement : sur les mesures publiées pour iPhone, le temps passé par mot suit le poids du modèle.

## Troisième critère : la note de qualité

Nous posons les mêmes 30 questions à chaque modèle : 10 de faits, 10 de raisonnement, 10 en français. La note classe les modèles à gros traits. Elle bouge d'un point ou deux d'un essai à l'autre et ne dit rien de votre usage à vous. Prenez-la comme un repère, pas comme un verdict.

{{table:live_models}}

## Quelques points de départ

- Mémoire limitée ou envie de réponses rapides : [Llama 3.2 1B](page:models/llama-3-2-1b), {{size:llama-3-2-1b}}, note de {{score:llama-3-2-1b}}.
- Un modèle compact sous licence permissive : [Qwen3 1.7B](page:models/qwen3-1-7b), {{size:qwen3-1-7b}}, mémoire minimale de {{memory:qwen3-1-7b}}.
- Pour écrire en français et dans d'autres langues : [SmolLM3 3B](page:models/smollm3-3b), dont l'éditeur déclare le français, note de {{score:smollm3-3b}}.
- Sur un appareil qui a beaucoup de mémoire : [Gemma 3n E2B](page:models/gemma-3n-e2b), qui demande {{memory:gemma-3n-e2b}}.

Rien ne vous oblige à choisir une fois pour toutes. Téléchargez-en deux, posez-leur la même question, gardez celui qui vous convient et supprimez l'autre.

## Et la licence ?

Elle compte si vous utilisez les réponses dans un cadre professionnel. Certaines licences sont permissives, d'autres posent des conditions. Le guide sur [les licences des modèles](page:guides/model-licenses) les passe en revue.

## Si vous avez Apple Intelligence

Sur un [appareil compatible](page:guides/apple-intelligence-supported-devices), vous pouvez aussi discuter avec le modèle intégré par Apple, sans rien télécharger. Les deux se complètent : passez de l'un à l'autre depuis le menu du modèle.

?? Quel est le meilleur LLM pour un iPhone 17 Pro ?
Sa mémoire lui permet de charger tous les modèles proposés. La page [iPhone 17 Pro](page:devices/iphone-17-pro) donne la liste et les vitesses publiées quand elles existent.

?? Un petit modèle est-il forcément mauvais ?
Non. Pour reformuler un texte ou répondre à une question simple, un modèle léger suffit souvent, et il répond plus vite. Il se trompe davantage sur les questions de raisonnement.
