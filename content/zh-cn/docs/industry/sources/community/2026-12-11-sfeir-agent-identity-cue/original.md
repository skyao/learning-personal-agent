来源：https://www.sfeir.com/articles/identite-agents-ia-agent-365/
取文：2026-12-13，直接下载后用 extract.py 抽取

# Identité des agents IA : Agent 365, Entra Agent ID, Cue

**Le 1er mai 2026, [Microsoft](https://www.sfeir.com/technologies/microsoft/) a ouvert Agent 365 à 15 dollars par utilisateur et par mois, ou inclus dans Microsoft 365 E7 à 99 dollars. Sa page produit recommande la licence pour « all users who interact with, own, manage, or sponsor Agent 365–managed agents ». Le 28 septembre, Manus a lancé Cue sur un autre choix : « each agent has its own email, phone number, wallet, and computer ». Dans les deux cas, l'agent a sa propre identité ; les deux modèles divergent sur la personne qui en répond. Une DSI qui n'y répond pas pour son SI laissera ses salariés y répondre agent par agent.**

## Modèle 1 : une identité dans l'annuaire, un parrain qui en répond

[Microsoft Agent 365](https://www.sfeir.com/technologies/microsoft-agent-365/) est un plan de contrôle : il gouverne des agents et n'en exécute aucun. Microsoft lui assigne trois fonctions, observer, gouverner et sécuriser, qui reposent sur :

- un **registre** qui inventorie les agents Microsoft et ceux d'autres éditeurs ;
- l'**identité** de chaque agent, fournie par Microsoft Entra Agent ID ;
- la **protection** de Microsoft Defender ;
- la **conformité des données** de Microsoft Purview.

Entra Agent ID est disponible pour tous les clients Microsoft Entra, et Microsoft précise que la vue d'inventaire de tous les agents ne demande qu'un rôle d'administration, sans licence particulière. Appliquer des contrôles aux agents (accès conditionnel, gouvernance des identités) demande la licence Agent 365, associée au moins à Entra P1 ou Microsoft 365 E3, ou Microsoft 365 E7.

L'agent inscrit dans Entra s'authentifie sous sa propre identité, et non sous celle d'un salarié, pour le compte d'un utilisateur ou de façon autonome, deux scénarios que Microsoft distingue. Il ne peut pas pour autant exister seul : « At least one sponsor is required for each agent identity and agent identity blueprint. » Le parrain (*sponsor*) représente le métier, décide du cycle de vie de l'agent, de ses accès et de son retrait, sans droits techniques d'administration. Microsoft Autopilot suit ce modèle : chaque Autopilot a, selon Microsoft, « its own Microsoft Entra Agent ID and a named manager » ([notre article](https://www.sfeir.com/articles/microsoft-autopilot-openclaw-ignite-2026/)).

La licence d'Agent 365 transpose cette règle dans le contrat : Microsoft facture l'agent à l'humain qui en répond. Chaque action remonte ainsi à une identité d'agent, puis à son parrain. La difficulté arrive au départ du parrain. Microsoft prévoit une tâche de workflow de départ, « Transfer agent identity sponsorships to manager », qui confie les agents parrainés au manager du partant (avec Microsoft 365 E7, ou Agent 365 associé au moins à Entra P1 ou Microsoft 365 E3). Pour un agent d'équipe, mieux vaut un groupe comme parrain : Entra l'accepte, et le départ d'un membre ne touche plus l'agent.

## Modèle 2 : une identité publique, sans annuaire

[Cue](https://www.sfeir.com/technologies/manus-cue/) donne à l'agent les attributs d'un interlocuteur à part entière. Il reçoit des e-mails, passe et reçoit des appels, paie, et Manus propose de réunir plusieurs agents dans une conversation de groupe où ils se passent le travail. Pour l'utilisateur, l'agent traite ses échanges sans passer par sa boîte. Cue est en accès anticipé, gratuit avec un code d'invitation ; l'annonce ne dit pas dans quels pays les numéros sont proposés.

Cette identité ne figure dans aucun annuaire d'entreprise, et personne n'y est désigné pour en répondre. Une entreprise dont un salarié utilise Cue pour son travail hérite de questions que ses outils d'identité ne savent pas traiter :

- qui récupère le numéro et l'adresse de l'agent quand son utilisateur part ;
- si les clients et fournisseurs qui lui ont écrit savent qu'ils parlaient à un agent ;
- qui contrôle le portefeuille, et avec quel plafond.

Sur le dernier point, d'autres éditeurs ont déjà posé des réponses : Cloudflare encadre le portefeuille d'un agent par une allocation, une liste de marchands et un montant maximum par transaction ([Cloudflare Wallets](https://www.sfeir.com/articles/cloudflare-wallets-identite-permissions-agents/)).

## Les deux modèles côte à côte

|  | Identité dans l'annuaire | Identité publique propre |
| --- | --- | --- |
| Exemple | Agents inscrits dans Entra et Agent 365, dont Autopilot | Cue (Manus) |
| Identité | Entra Agent ID, journaux au nom de l'agent | E-mail, numéro de téléphone, portefeuille et ordinateur de l'agent |
| Qui en répond | Un parrain obligatoire, personne ou groupe | Personne de désigné |
| Au départ du salarié | Transférer le parrainage, ou désactiver l'identité | Récupérer ou fermer chaque canal de l'agent |
| Prix au 11/12/2026 | 15 $ par utilisateur et par mois, engagement annuel, ou E7 à 99 $ ; inventaire sans licence particulière | Gratuit en accès anticipé, sur invitation |

## La règle qu'une DSI peut poser dès maintenant

Agent 365 couvre l'environnement Microsoft. Un dot d'[OpenAI](https://www.sfeir.com/technologies/openai/), un agent Muse ou une installation d'OpenClaw n'y figurent pas d'office : Microsoft indique que les agents construits ailleurs demandent des étapes d'inscription supplémentaires. Une politique d'identité des agents peut donc commencer par une règle courte, valable quel que soit l'éditeur : **aucun agent n'accède aux outils de l'entreprise sans une identité inscrite dans un registre et un parrain nommé**.

Cette règle reprend le principe « Know Your Agent » des [Tendances Tech 2026](https://www.sfeir.com/technologies/tendances-tech-2026/) de SFEIR et WEnvision ([le passeport des agents](https://www.sfeir.com/articles/know-your-agent-passeport-identite/)). Elle se combine avec un justificatif propre à chaque agent plutôt qu'une clé partagée, ce que propose le Workload Authorization Grant d'Anthropic ([notre analyse](https://www.sfeir.com/articles/workload-authorization-grant-anthropic-identite-agents/)). La [check-list d'offboarding](https://www.sfeir.com/articles/offboarding-agents-ia/) montre ce qu'elle épargne le jour où un salarié part.

Pour les agents d'équipe, ceux qui restent quand les personnes partent, le parrain est un groupe plutôt qu'un individu. Tous les groupes ne conviennent pas : Entra accepte les groupes à appartenance dynamique (sécurité ou Microsoft 365) et les groupes Microsoft 365 à appartenance attribuée, mais refuse les groupes de sécurité attribués et les groupes assignables à des rôles. Notre article sur les [agents d'équipe](https://www.sfeir.com/articles/agents-ia-equipe-jardiniers/) et notre [article pilier](https://www.sfeir.com/articles/agent-ia-personnel-ou-agent-equipe/) développent cette répartition entre [directeur de cabinet](https://www.sfeir.com/concepts/directeur-de-cabinet-ia/) et [secrétaire général](https://www.sfeir.com/concepts/secretaire-general-ia/). La notion elle-même est définie dans la fiche [identité d'agent](https://www.sfeir.com/concepts/identite-agent/).

## Questions fréquentes

### Microsoft Agent 365 est-il un agent IA ?

Non. Agent 365 est le plan de contrôle des agents : registre, identité Entra Agent ID, protection Defender, conformité Purview. Il recense les agents, il n'en exécute aucun.

### Combien coûte Microsoft Agent 365 ?

15 dollars par utilisateur et par mois avec engagement annuel, ou inclus dans Microsoft 365 E7 à 99 dollars. Microsoft recommande une licence pour chaque utilisateur qui utilise, possède, gère ou parraine des agents gérés par Agent 365. La vue d'inventaire des agents ne demande qu'un rôle d'administration.

### Qu'est-ce qu'Entra Agent ID ?

Le service de Microsoft Entra qui crée et gère les identités des agents IA. Chaque identité d'agent a au moins un parrain, une personne ou un groupe qui répond de son usage et de son cycle de vie.

### Un agent IA peut-il avoir son propre numéro de téléphone ?

Oui. Cue, l'agent de Manus, donne à chaque agent un e-mail, un numéro de téléphone, un portefeuille et un ordinateur. Manus ne publie pas la liste des pays où les numéros sont proposés.

## Sources

1. [Microsoft 365 E7 and Agent 365 are now generally available](https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295), Microsoft Tech Community, 01/05/2026 : disponibilité générale, 15 $ par utilisateur et par mois, E7 à 99 $
2. [Microsoft Agent 365](https://www.microsoft.com/en-us/microsoft-agent-365), page produit Microsoft, consultée le 11/12/2026 : engagement annuel, licence par utilisateur, registre, Entra, Defender, Purview
3. [Microsoft Entra licensing](https://learn.microsoft.com/en-us/entra/fundamentals/licensing), Microsoft Learn, mis à jour le 17/11/2026 : Agent ID ouvert à tous les clients Entra, licences des contrôles pour agents
4. [Agent Registry convergence with Microsoft Agent 365](https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence), Microsoft Learn, mis à jour le 08/12/2026 : registre unique dans Agent 365, vue d'inventaire sans licence particulière
5. [Administrative relationships in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers), Microsoft Learn, mis à jour le 08/12/2026 : parrain obligatoire, rôle du parrain, groupes parrains
6. [What's new in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id), Microsoft Learn, mis à jour le 09/12/2026 : disponibilité générale, scénarios pour le compte d'un utilisateur et autonomes
7. [Agent identity sponsor tasks in Lifecycle Workflows](https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks), Microsoft Learn, mis à jour le 08/12/2026 : transfert du parrainage au départ, licences
8. [Introducing Manus 2.0](https://manus.im/blog/introducing-manus-2-0), Manus, 28/09/2026 : Cue, identité propre de chaque agent, accès anticipé gratuit sur invitation, conversations de groupe

Passer à l’action
