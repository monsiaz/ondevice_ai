slug: glossaire
title: Glossaire de l'IA locale : LLM, MLX, quantification | OnDeviceAI
h1: Les mots de l'IA sur l'appareil
description: Douze termes que l'on croise en faisant tourner un modèle de langage sur un iPhone, de LLM et MLX à fenêtre de contexte, chacun expliqué en quelques lignes.
updated: 2026-12-11
related: guides/what-is-on-device-ai, guides/mlx-and-gguf, guides/model-licenses
---
Des définitions courtes, écrites pour qui veut utiliser un modèle sur un téléphone, pas en entraîner un. Chaque entrée renvoie à la page qui montre l'idée en situation.

## LLM

Un grand modèle de langage (large language model) est un programme qui écrit du texte en prédisant le morceau de phrase suivant, encore et encore. Il a lu énormément de texte pendant son entraînement et garde ce qu'il en a retenu sous forme de nombres, les poids. Le guide [Un modèle de langage sur votre iPhone](page:guides/run-llm-on-iphone) montre comment en lancer un.

## IA sur l'appareil

Un modèle qui tourne sur votre propre appareil plutôt que sur les serveurs d'une entreprise. Votre question ne quitte pas le téléphone, et la réponse n'a pas besoin de connexion. Voir [L'IA sur l'appareil, expliquée avec un iPhone](page:guides/what-is-on-device-ai).

## MLX

La bibliothèque open source d'Apple pour faire tourner des modèles d'apprentissage automatique sur les puces Apple. OnDeviceAI s'en sert pour les modèles ouverts que vous téléchargez. La suite dans [MLX et GGUF sur iPhone](page:guides/mlx-and-gguf).

## GGUF

Un format de fichier pour les poids d'un modèle, utilisé par le projet llama.cpp et les apps qui reposent dessus. OnDeviceAI ne l'utilise pas : les modèles de son catalogue sont des conversions MLX. Le [même guide](page:guides/mlx-and-gguf) met les deux côte à côte.

## Quantification 4 bits

Enregistrer chaque poids d'un modèle sur moins de bits qu'à l'entraînement, ici quatre. Le fichier devient bien plus petit et tient dans la mémoire d'un téléphone, au prix d'une légère perte de précision. Tous les modèles du [catalogue](page:models) sont des versions 4 bits.

## Jetons par seconde

Un jeton (token) est un morceau de mot, et un modèle écrit un jeton à la fois. Le nombre de jetons par seconde dit à quelle vitesse le texte apparaît. Chaque [page de modèle](page:models) donne les vitesses dont nous avons une source, et dit d'où elles viennent.

## Fenêtre de contexte

La quantité de texte qu'un modèle peut prendre en compte d'un coup : vos messages, ses réponses et vos instructions réunis. Elle se compte en jetons, {{context:qwen3-1-7b}} pour Qwen3 1.7B par exemple. Quand une conversation la dépasse, l'app vous propose d'en commencer une nouvelle.

## Mémoire unifiée

Sur un iPhone, le processeur et la puce graphique partagent une seule réserve de mémoire, et le modèle doit y tenir à côté du système et de vos autres apps. C'est pourquoi la mémoire décide des modèles qu'un appareil peut faire tourner : Llama 3.2 1B demande {{memory:llama-3-2-1b}}. Le guide [La mémoire des iPhone, modèle par modèle](page:guides/iphone-ram) indique ce dont dispose chaque iPhone.

## Apple Intelligence

L'ensemble des fonctions d'IA d'Apple, avec un modèle de langage intégré aux iPhone et iPad récents. OnDeviceAI peut discuter avec ce modèle, sans rien télécharger. Voir la [page Apple Intelligence](page:features/apple-intelligence) et la [liste des appareils compatibles](page:guides/apple-intelligence-supported-devices).

## Poids ouverts

Un modèle dont les poids sont publiés : chacun peut télécharger le fichier et le faire tourner sur son propre matériel. Cela ne veut pas toujours dire open source au sens strict, c'est la licence qui dit ce que vous avez le droit d'en faire. La [bibliothèque de modèles](page:features/model-library) ne propose que des modèles à poids ouverts.

## Licence sous conditions

Une licence qui autorise l'usage d'un modèle en posant des conditions, par exemple une politique d'usage acceptable ou une limite à l'usage commercial. La Llama 3.2 Community License et les Gemma Terms of Use sont de ce type ; Apache 2.0 ne l'est pas. Le guide [Ce que la licence d'un modèle vous permet](page:guides/model-licenses) les passe en revue.

## Erreur d'un modèle

Un modèle de langage peut affirmer une chose fausse avec aplomb, rater un calcul ou inventer une référence. C'est une propriété de la technique, pas le défaut d'une app en particulier. Vérifiez ce qui compte, et faites un appui long sur une réponse dans l'app pour la signaler. La [page d'assistance](page:support) en dit plus.
