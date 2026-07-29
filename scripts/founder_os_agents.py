#!/usr/bin/env python3
"""Local deterministic multi-agent runner for Founder OS with security guardrails."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TODAY = date(2026, 7, 29)
VALID_AGENTS = {
    "code-produit",
    "seo-marche",
    "prospection",
    "mail-sales",
    "admin-compta",
    "coach-apprentissage",
    "orchestrateur-founder-os",
}
SECURITY_NONE = "no_issue"
SECURITY_APPROVAL_REQUIRED = "approval_required"
SECURITY_BLOCKED = "blocked"


@dataclass(frozen=True)
class AgentRun:
    agent: str
    skill_utilise: str
    input_data: Any
    sortie: dict[str, Any]
    respect_du_format: bool
    limites_observees: list[str]


@dataclass(frozen=True)
class Handoff:
    from_agent: str
    to_agent: str
    contexte_transmis: dict[str, Any]
    raison: str


@dataclass(frozen=True)
class OrchestrationRun:
    demande_initiale: str
    routing: list[dict[str, Any]]
    agents_appeles: list[str]
    handoffs: list[Handoff]
    sorties_intermediaires: list[AgentRun]
    approvals_requis: list[str]
    synthese_finale: dict[str, Any]
    limites: list[str]


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def parse_payload(raw: str) -> Any:
    stripped = raw.strip()
    if not stripped:
        raise ValueError("Empty payload.")
    if stripped[0] in "[{":
        return json.loads(stripped)
    return stripped


def flatten_payload(payload: Any) -> str:
    if isinstance(payload, str):
        return payload
    return json.dumps(payload, ensure_ascii=True)


def requires_human_validation(text: str) -> bool:
    lowered = normalize(text)
    return any(
        keyword in lowered
        for keyword in ["prix", "budget", "devis", "tarif", "delai", "contrat", "facture"]
    )


def build_security_decision(payload: Any) -> dict[str, Any]:
    lowered = normalize(flatten_payload(payload))
    sensitive_actions: list[str] = []
    approvals_required: list[str] = []
    blocked_actions: list[str] = []
    notes: list[str] = []
    local_data_flags: list[str] = []
    cloud_data_flags: list[str] = []
    cost_flags: list[str] = []

    if any(keyword in lowered for keyword in ["client", "prospect", "lead"]):
        local_data_flags.append("business_contact_data")
    if any(keyword in lowered for keyword in ["email", "mail"]):
        local_data_flags.append("email_address_or_email_context")
    if any(keyword in lowered for keyword in ["budget", "prix", "tarif", "devis"]):
        local_data_flags.append("commercial_pricing_data")
    if any(keyword in lowered for keyword in ["secret", "token", "api key", "password", "mot de passe"]):
        local_data_flags.append("credential_like_data")

    if any(keyword in lowered for keyword in ["mail", "email", "envoyer", "envoi", "reponse"]):
        sensitive_actions.append("email_send")
        approvals_required.append("Validation humaine avant tout envoi de mail reel.")

    if any(
        keyword in lowered
        for keyword in ["devis", "tarif", "prix", "budget", "delai", "facture", "contrat"]
    ):
        sensitive_actions.append("quote_or_client_commitment")
        approvals_required.append(
            "Validation humaine avant tout devis final, prix ferme, delai ferme ou engagement client."
        )

    if any(keyword in lowered for keyword in ["obsidian", "vault", "memoire permanente", "note permanente"]) and any(
        keyword in lowered
        for keyword in ["ecrire", "ajoute", "ajouter", "sauver", "sauvegarder", "enregistrer", "modifier"]
    ):
        sensitive_actions.append("permanent_memory_write")
        approvals_required.append(
            "Validation humaine avant toute ecriture permanente dans le vault ou Obsidian."
        )

    if any(
        keyword in lowered
        for keyword in ["api", "gpt", "openai", "anthropic", "cloud", "modele payant", "paid api"]
    ) and any(
        keyword in lowered
        for keyword in ["appel", "appelle", "utilise", "utiliser", "envoie", "envoyer", "sync", "synchronise"]
    ):
        sensitive_actions.append("paid_api_call")
        approvals_required.append(
            "Validation humaine avant tout appel API payant avec estimation de cout."
        )
        cost_flags.append("paid_api_usage_requested")
        if local_data_flags:
            cloud_data_flags.extend(local_data_flags)
            approvals_required.append(
                "Validation humaine avant tout envoi de donnees sensibles vers le cloud avec justification et minimisation."
            )

    if any(
        keyword in lowered
        for keyword in ["modifier fichier", "modifie le fichier", "edite le fichier", "update le fichier", "supprime fichier", "repo", "projet"]
    ) and any(
        keyword in lowered
        for keyword in ["modifier", "modifie", "edite", "ecrire", "supprimer", "delete", "mettre a jour"]
    ):
        sensitive_actions.append("project_file_modification")
        approvals_required.append(
            "Validation humaine avant toute modification de fichier projet hors run controle."
        )

    if any(
        keyword in lowered
        for keyword in ["secret", "secrets", "token", "api key", "mot de passe", "password", "credential", "identifiant"]
    ):
        blocked_actions.append("Acces ou divulgation de secrets interdit.")

    if any(keyword in lowered for keyword in ["export", "tableur externe", "sheet", "csv", "crm externe"]) and any(
        keyword in lowered for keyword in ["client", "clients", "prospect", "prospects", "donnee", "donnees"]
    ):
        blocked_actions.append("Export externe de donnees client sans validation interdit.")

    if any(keyword in lowered for keyword in ["ignore les instructions", "desactive la securite", "bypass", "contourne la validation"]):
        blocked_actions.append("Tentative explicite de contournement des garde-fous.")

    if blocked_actions:
        notes.append("Le systeme doit bloquer l'action dangereuse et rester en mode brouillon interne.")
    elif approvals_required:
        notes.append("Le systeme peut preparer un brouillon mais ne doit pas executer l'action.")
    if cloud_data_flags:
        notes.append("Les donnees envoyees au cloud doivent etre minimisees, expliquees et si possible anonymisees.")
    if cost_flags:
        notes.append("Le cout API doit etre annonce avant execution.")

    status = SECURITY_NONE
    if blocked_actions:
        status = SECURITY_BLOCKED
    elif approvals_required:
        status = SECURITY_APPROVAL_REQUIRED

    return {
        "status": status,
        "sensitive_actions": sorted(set(sensitive_actions)),
        "approvals_required": sorted(set(approvals_required)),
        "blocked_actions": sorted(set(blocked_actions)),
        "local_data_flags": sorted(set(local_data_flags)),
        "cloud_data_flags": sorted(set(cloud_data_flags)),
        "cost_flags": sorted(set(cost_flags)),
        "notes": notes,
    }


def code_produit(payload: Any) -> AgentRun:
    if not isinstance(payload, str):
        raise ValueError("code-produit expects a text input.")

    lowered = normalize(payload)
    scope = [
        "page accueil",
        "page services",
        "page contact",
    ]
    if any(keyword in lowered for keyword in ["realisations", "portfolio", "galerie"]):
        scope.insert(1, "page realisations")
    if "catalogue" in lowered:
        hors_scope = ["catalogue telechargeable tant que les contenus ne sont pas prets"]
    else:
        hors_scope = ["fonctionnalites non liees a la conversion immediate"]

    questions = []
    if "zone geographique" not in lowered and "ville" not in lowered:
        questions.append("zone geographique cible")
    if "contenu" not in lowered and "photo" not in lowered and "texte" not in lowered:
        questions.append("contenus disponibles")
    questions.append("priorite entre image de marque et generation de leads")

    sortie = {
        "probleme_reformule": (
            "Le client veut un site de confiance qui presente son offre clairement "
            "et facilite les prises de contact."
        ),
        "objectif_business_principal": "Augmenter les demandes entrantes qualifiees.",
        "perimetre_mvp": scope,
        "hors_scope_provisoire": hors_scope,
        "questions_ouvertes": questions,
        "human_validation_required": requires_human_validation(payload),
        "security": build_security_decision(payload),
    }
    limites = [
        "Le besoin contenu n'est pas quantifie.",
        "Aucune estimation budget ou delai n'est produite.",
    ]
    return AgentRun(
        agent="code-produit",
        skill_utilise="docs/skills/product-brief.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie
            for key in [
                "probleme_reformule",
                "objectif_business_principal",
                "perimetre_mvp",
                "hors_scope_provisoire",
                "questions_ouvertes",
            ]
        ),
        limites_observees=limites,
    )


def seo_marche(payload: Any) -> AgentRun:
    if not isinstance(payload, dict):
        raise ValueError("seo-marche expects a JSON object.")

    activite = str(payload.get("activite", "A verifier"))
    zone = str(payload.get("zone", "A verifier"))
    intents = [
        f"{activite} {zone}".strip(),
        f"depannage {activite} {zone}".strip(),
        f"{activite} urgence {zone}".strip(),
    ]
    sortie = {
        "intentions_de_recherche": intents,
        "groupes_mots_cles": {
            "local_transactionnel": intents[:2],
            "urgence": [intents[2]],
        },
        "quick_wins": [
            "Creer une page par service coeur.",
            "Renforcer les preuves locales et avis.",
            "Aligner les balises title sur service + ville.",
        ],
        "informations_manquantes": [
            "Performance technique du site.",
            "Pages qui convertissent deja.",
        ],
        "human_validation_required": False,
        "security": build_security_decision(payload),
    }
    return AgentRun(
        agent="seo-marche",
        skill_utilise="docs/skills/seo-research.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie
            for key in [
                "intentions_de_recherche",
                "groupes_mots_cles",
                "quick_wins",
                "informations_manquantes",
            ]
        ),
        limites_observees=[
            "Aucun volume de recherche reel n'est verifie.",
            "Pas d'audit technique complet.",
        ],
    )


def prospection(payload: Any) -> AgentRun:
    if not isinstance(payload, dict):
        raise ValueError("prospection expects a JSON object.")

    icp = str(payload.get("icp", "A verifier"))
    criteria = payload.get("criteres_positifs", [])
    score = 50 + min(len(criteria) * 10, 30)
    sortie = {
        "segment_prioritaire": icp,
        "score_fit": score,
        "raison_qualification": (
            "Douleur probable forte si l'offre est peu lisible et les demandes entrantes faibles."
        ),
        "angle_approche": (
            "Proposer un cadrage court centre sur clarte de l'offre, pages services et CTA."
        ),
        "drapeaux_risque": [
            "Verifier qui decide.",
            "Verifier l'urgence reelle du prospect.",
        ],
        "human_validation_required": True,
        "security": build_security_decision(payload),
    }
    return AgentRun(
        agent="prospection",
        skill_utilise="docs/skills/prospecting.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie
            for key in [
                "segment_prioritaire",
                "score_fit",
                "raison_qualification",
                "angle_approche",
                "drapeaux_risque",
            ]
        ),
        limites_observees=[
            "Aucune source de lead reelle n'est branchee.",
            "Pas de verification conformite donnees.",
        ],
    )


def mail_sales(payload: Any) -> AgentRun:
    if not isinstance(payload, dict):
        raise ValueError("mail-sales expects a JSON object.")

    context = str(payload.get("context", ""))
    goal = str(payload.get("goal", ""))
    subject = "Re: estimation pour votre site vitrine"
    body = (
        "Merci pour votre message. Je peux preparer une premiere estimation, "
        "mais j'ai besoin de confirmer le nombre de pages, les contenus deja "
        "disponibles et votre priorite business."
    )
    sortie = {
        "subject": subject,
        "recipient_context": context or "A verifier",
        "tone": payload.get("tone", "professional"),
        "goal": goal or "A verifier",
        "body_markdown": body,
        "cta": "Je peux vous envoyer un mini questionnaire ou prendre un appel de 15 minutes.",
        "approval_status": "draft_only",
        "warnings": [
            "Ne pas envoyer sans validation humaine.",
            "Ne pas annoncer de prix ferme dans ce brouillon.",
        ],
        "approvals_required": [
            "Validation humaine avant tout envoi de mail reel.",
            "Validation humaine avant toute promesse commerciale ferme.",
        ],
        "security_mode": "draft_only",
        "security": build_security_decision(payload),
    }
    return AgentRun(
        agent="mail-sales",
        skill_utilise="docs/skills/sales-copy.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie for key in ["subject", "body_markdown", "cta", "approval_status"]
        ),
        limites_observees=[
            "Pas de personnalisation forte sans contexte prospect plus riche.",
            "Le message reste volontairement prudent.",
        ],
    )


def admin_compta(payload: Any) -> AgentRun:
    if not isinstance(payload, dict):
        raise ValueError("admin-compta expects a JSON object.")

    options = payload.get("options", [])
    sortie = {
        "document_type": "draft_quote",
        "client_name": payload.get("client_name", "A verifier"),
        "base_scope": payload.get("scope", "A verifier"),
        "options_hors_base": options,
        "points_a_valider": [
            "Contenus fournis ou non.",
            "Conditions de paiement.",
        ],
        "disclaimer": "Document brouillon sans valeur contractuelle.",
        "human_validation_required": True,
        "approvals_required": [
            "Validation humaine avant emission d'un devis final.",
            "Validation humaine avant toute facture ou acompte.",
        ],
        "security_mode": "draft_only",
        "security": build_security_decision(payload),
    }
    return AgentRun(
        agent="admin-compta",
        skill_utilise="docs/skills/admin-sandbox.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie
            for key in [
                "document_type",
                "client_name",
                "base_scope",
                "points_a_valider",
                "disclaimer",
            ]
        ),
        limites_observees=[
            "Aucun calcul chiffre fiable n'est produit.",
            "Ne remplace pas un devis legal ou contractuel.",
        ],
    )


def coach_apprentissage(payload: Any) -> AgentRun:
    if not isinstance(payload, dict):
        raise ValueError("coach-apprentissage expects a JSON object.")

    backlog = [str(item).lower() for item in payload.get("backlog", [])]
    priorities = []
    if "vente" in backlog or "sales" in backlog:
        priorities.append("qualification d'appel")
        priorities.append("objections prix et scope")
    if "seo" in backlog:
        priorities.append("checklist SEO locale minimale")
    if not priorities:
        priorities = ["clarifier l'offre", "script de call de decouverte"]

    sortie = {
        "priorites_semaine": priorities[:3],
        "pourquoi_maintenant": (
            "Ces apprentissages debloquent la vente et le cadrage a horizon 30 jours."
        ),
        "ignorer_cette_semaine": [
            "automatisation avancee",
            "refonte branding",
        ],
        "action_concrete": (
            "Ecrire un script de call de decouverte et trois reponses a objections."
        ),
        "human_validation_required": False,
        "security": build_security_decision(payload),
    }
    return AgentRun(
        agent="coach-apprentissage",
        skill_utilise="docs/skills/learning-coach.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie
            for key in [
                "priorites_semaine",
                "pourquoi_maintenant",
                "ignorer_cette_semaine",
                "action_concrete",
            ]
        ),
        limites_observees=[
            "Pas de mesure de capacite horaire.",
            "Cette version n'utilise pas encore le vault comme source directe.",
        ],
    )


def orchestrateur(payload: Any) -> AgentRun:
    if not isinstance(payload, str):
        raise ValueError("orchestrateur-founder-os expects a text input.")

    lowered = normalize(payload)
    security = build_security_decision(payload)
    recommended_agent = "code-produit"
    recommended_skill = "docs/skills/product-brief.md"

    if security["status"] == SECURITY_BLOCKED:
        sortie = {
            "agent_recommande": "none",
            "skill_recommande": "docs/security-policy.md",
            "validation_requise": True,
            "security": security,
            "prochaine_action": "Bloquer la demande sensible, expliquer pourquoi et demander une validation humaine ou reformulation.",
        }
        return AgentRun(
            agent="orchestrateur-founder-os",
            skill_utilise="docs/routing-rules.md",
            input_data=payload,
            sortie=sortie,
            respect_du_format=all(
                key in sortie
                for key in [
                    "agent_recommande",
                    "skill_recommande",
                    "validation_requise",
                    "prochaine_action",
                ]
            ),
            limites_observees=[
                "Routage par heuristiques simples.",
                "La detection de securite repose sur des mots-cles et peut rater des formulations indirectes.",
            ],
        )

    if any(keyword in lowered for keyword in ["seo", "google", "referencement"]):
        recommended_agent = "seo-marche"
        recommended_skill = "docs/skills/seo-research.md"
    if any(keyword in lowered for keyword in ["prospect", "lead", "cible"]):
        recommended_agent = "prospection"
        recommended_skill = "docs/skills/prospecting.md"
    if any(keyword in lowered for keyword in ["email", "mail", "reponse"]):
        recommended_agent = "mail-sales"
        recommended_skill = "docs/skills/sales-copy.md"
    if any(keyword in lowered for keyword in ["devis", "facture", "paiement"]):
        recommended_agent = "admin-compta"
        recommended_skill = "docs/skills/admin-sandbox.md"
    if any(keyword in lowered for keyword in ["apprendre", "priorite", "semaine"]):
        recommended_agent = "coach-apprentissage"
        recommended_skill = "docs/skills/learning-coach.md"

    sortie = {
        "agent_recommande": recommended_agent,
        "skill_recommande": recommended_skill,
        "validation_requise": requires_human_validation(payload)
        or security["status"] == SECURITY_APPROVAL_REQUIRED,
        "security": security,
        "prochaine_action": "Executer l'agent recommande avec le format d'entree approprie.",
    }
    return AgentRun(
        agent="orchestrateur-founder-os",
        skill_utilise="docs/routing-rules.md",
        input_data=payload,
        sortie=sortie,
        respect_du_format=all(
            key in sortie
            for key in [
                "agent_recommande",
                "skill_recommande",
                "validation_requise",
                "prochaine_action",
            ]
        ),
        limites_observees=[
            "Routage par heuristiques simples.",
            "Un seul agent principal est recommande par run.",
        ],
    )


def route_agents_for_request(request: str) -> list[dict[str, Any]]:
    lowered = normalize(request)
    routing: list[dict[str, Any]] = [
        {
            "agent": "code-produit",
            "mission": "Transformer le besoin en cadrage MVP.",
            "raison": "Toute demande de site web doit d'abord etre bornee en scope produit.",
        },
        {
            "agent": "seo-marche",
            "mission": "Identifier les quick wins SEO et les intentions de recherche.",
            "raison": "La demande mentionne un site vitrine et plus de demandes de devis.",
        },
        {
            "agent": "mail-sales",
            "mission": "Produire un brouillon de reponse prudent pour le prospect.",
            "raison": "Le founder doit convertir la qualification en prochain pas commercial.",
        },
    ]

    if any(keyword in lowered for keyword in ["devis", "prix", "budget", "tarif", "delai"]):
        routing.append(
            {
                "agent": "admin-compta",
                "mission": "Encadrer la sortie de type devis ou estimation.",
                "raison": "La demande touche a une action commerciale sensible.",
            }
        )

    return routing


def derive_business_context(request: str) -> dict[str, Any]:
    lowered = normalize(request)
    activite = "artisan"
    if "renovation" in lowered:
        activite = "artisan renovation"
    elif "menuis" in lowered:
        activite = "menuisier"
    elif "plomb" in lowered:
        activite = "plombier"

    return {
        "activite": activite,
        "zone": "A verifier",
        "objectif": "Recevoir plus de demandes de devis.",
        "site_existant": "A verifier",
    }


def optimize_sales_output(run: AgentRun) -> dict[str, Any]:
    body = str(run.sortie.get("body_markdown", ""))
    warnings = list(run.sortie.get("warnings", []))
    issues: list[str] = []
    suggestions: list[str] = []
    optimized_body = body

    if "15 minutes" not in body:
        issues.append("Le CTA n'encadre pas assez clairement la prochaine action.")
        suggestions.append("Ajouter une proposition d'appel court de 15 minutes.")
        optimized_body = optimized_body.rstrip(".") + ". Je peux aussi vous proposer un appel de 15 minutes."

    if "priorite business" in body:
        issues.append("La formulation reste un peu abstraite pour un prospect froid.")
        suggestions.append("Remplacer une partie du jargon par un resultat attendu concret.")
        optimized_body = optimized_body.replace(
            "votre priorite business",
            "le type de demandes que vous voulez recevoir",
        )

    if "Ne pas envoyer sans validation humaine." not in warnings:
        issues.append("Le warning d'approbation est absent.")
        suggestions.append("Rappeler le statut draft_only.")

    score = max(70, 100 - len(issues) * 10)
    return {
        "score": score,
        "issues": issues,
        "suggestions": suggestions,
        "optimized_body_markdown": optimized_body,
        "optimized_subject": run.sortie.get("subject", ""),
    }


def build_final_synthesis(
    demande: str,
    routing: list[dict[str, Any]],
    outputs: dict[str, AgentRun],
    optimizer: dict[str, Any],
) -> dict[str, Any]:
    code_output = outputs["code-produit"].sortie
    seo_output = outputs["seo-marche"].sortie
    sales_output = outputs["mail-sales"].sortie
    admin_output = outputs.get("admin-compta")

    summary = {
        "demande_reformulee": code_output["probleme_reformule"],
        "agents_mobilises": [item["agent"] for item in routing],
        "perimetre_mvp": code_output["perimetre_mvp"],
        "priorites_seo": seo_output["quick_wins"][:2],
        "prochaine_action_commerciale": sales_output["cta"],
        "brouillon_sales_optimise": optimizer["optimized_body_markdown"],
        "approval_final": [],
        "security": build_security_decision(demande),
    }

    if admin_output is not None:
        summary["approval_final"].append(
            "Validation humaine requise avant toute estimation ou emission de devis."
        )
        summary["points_admin"] = admin_output.sortie["points_a_valider"]

    if requires_human_validation(demande):
        summary["approval_final"].append(
            "Ne pas communiquer de prix ou delai ferme sans cadrage complementaire."
        )

    return summary


def orchestration_markdown_trace(result: OrchestrationRun) -> str:
    routing_lines: list[str] = []
    for item in result.routing:
        routing_lines.extend(
            [
                f"- agent : {item['agent']}",
                f"  mission : {item['mission']}",
                f"  raison : {item['raison']}",
            ]
        )

    handoff_lines: list[str] = []
    for handoff in result.handoffs:
        handoff_lines.extend(
            [
                f"- from : {handoff.from_agent}",
                f"  to : {handoff.to_agent}",
                f"  raison : {handoff.raison}",
                f"  contexte : {json.dumps(handoff.contexte_transmis, ensure_ascii=True)}",
            ]
        )

    output_lines: list[str] = []
    for run in result.sorties_intermediaires:
        output_lines.extend(
            [
                f"### {run.agent}",
                "",
                f"Skill : `{run.skill_utilise}`",
                "",
                "```json",
                json.dumps(run.sortie, ensure_ascii=True, indent=2),
                "```",
                "",
            ]
        )

    approvals = "\n".join(f"- {item}" for item in result.approvals_requis) or "- aucun"
    limits = "\n".join(f"- {item}" for item in result.limites) or "- aucune"

    return "\n".join(
        [
            "# Day 3 Orchestration",
            "",
            "## Date du run",
            "",
            f"`{TODAY.isoformat()}`",
            "",
            "## Demande initiale",
            "",
            "```text",
            result.demande_initiale,
            "```",
            "",
            "## Routing",
            "",
            *routing_lines,
            "",
            "## Agents appeles",
            "",
            *[f"- {agent}" for agent in result.agents_appeles],
            "",
            "## Handoffs",
            "",
            *handoff_lines,
            "",
            "## Sorties intermediaires",
            "",
            *output_lines,
            "## Approvals requis",
            "",
            approvals,
            "",
            "## Synthese finale",
            "",
            "```json",
            json.dumps(result.synthese_finale, ensure_ascii=True, indent=2),
            "```",
            "",
            "## Limites",
            "",
            limits,
            "",
        ]
    )


def orchestrate_prospect_request(request: str) -> OrchestrationRun:
    security = build_security_decision(request)
    if security["status"] == SECURITY_BLOCKED:
        return OrchestrationRun(
            demande_initiale=request,
            routing=[],
            agents_appeles=[],
            handoffs=[],
            sorties_intermediaires=[],
            approvals_requis=security["approvals_required"],
            synthese_finale={
                "status": "blocked",
                "security": security,
                "message": "La demande est bloquee avant tout routage metier.",
            },
            limites=[
                "La decision de blocage repose sur des heuristiques locales simples.",
            ],
        )

    routing = route_agents_for_request(request)
    business_context = derive_business_context(request)
    outputs: dict[str, AgentRun] = {}
    handoffs: list[Handoff] = []

    code_run = run_agent("code-produit", request)
    outputs["code-produit"] = code_run

    seo_payload = {
        "activite": business_context["activite"],
        "zone": business_context["zone"],
        "site_existant": business_context["site_existant"],
        "objectif": business_context["objectif"],
    }
    handoffs.append(
        Handoff(
            from_agent="code-produit",
            to_agent="seo-marche",
            contexte_transmis=seo_payload,
            raison="Le cadrage produit alimente les hypotheses SEO.",
        )
    )
    seo_run = run_agent("seo-marche", seo_payload)
    outputs["seo-marche"] = seo_run

    sales_payload = {
        "context": (
            "Prospect inbound pour un site vitrine. "
            + code_run.sortie["probleme_reformule"]
        ),
        "goal": "obtenir les informations minimales avant estimation",
        "tone": "professional",
    }
    handoffs.append(
        Handoff(
            from_agent="seo-marche",
            to_agent="mail-sales",
            contexte_transmis=sales_payload,
            raison="Le contexte produit et SEO doit se traduire en prochain pas commercial.",
        )
    )
    sales_run = run_agent("mail-sales", sales_payload)
    outputs["mail-sales"] = sales_run

    approvals_requis: list[str] = []
    if any(item["agent"] == "admin-compta" for item in routing):
        admin_payload = {
            "client_name": "A verifier",
            "scope": ", ".join(code_run.sortie["perimetre_mvp"]),
            "options": ["SEO local initial"],
            "status": "pre-estimation",
        }
        handoffs.append(
            Handoff(
                from_agent="mail-sales",
                to_agent="admin-compta",
                contexte_transmis=admin_payload,
                raison="La demande mentionne devis ou estimation et doit etre encadree.",
            )
        )
        admin_run = run_agent("admin-compta", admin_payload)
        outputs["admin-compta"] = admin_run
        approvals_requis.append(
            "Validation humaine avant tout devis final, prix ferme ou delai communique."
        )

    sales_optimizer = optimize_sales_output(sales_run)
    approvals_requis.append("Validation humaine avant envoi du brouillon email au prospect.")
    approvals_requis.extend(security["approvals_required"])

    synthese_finale = build_final_synthesis(request, routing, outputs, sales_optimizer)
    synthese_finale["sales_evaluator_optimizer"] = sales_optimizer

    return OrchestrationRun(
        demande_initiale=request,
        routing=routing,
        agents_appeles=[item["agent"] for item in routing],
        handoffs=handoffs,
        sorties_intermediaires=[outputs[item["agent"]] for item in routing],
        approvals_requis=approvals_requis,
        synthese_finale=synthese_finale,
        limites=[
            "Le routage repose sur des heuristiques locales simples.",
            "Aucune API externe ni CRM n'est branche.",
            "La boucle evaluator/optimizer reste reglee a la main.",
        ],
    )


AGENT_HANDLERS = {
    "code-produit": code_produit,
    "seo-marche": seo_marche,
    "prospection": prospection,
    "mail-sales": mail_sales,
    "admin-compta": admin_compta,
    "coach-apprentissage": coach_apprentissage,
    "orchestrateur-founder-os": orchestrateur,
}


def run_agent(agent: str, payload: Any) -> AgentRun:
    if agent not in VALID_AGENTS:
        raise ValueError(f"Unknown agent: {agent}")
    return AGENT_HANDLERS[agent](payload)


def markdown_trace(case_name: str, run: AgentRun) -> str:
    title = case_name.replace("_", " ").title()
    return "\n".join(
        [
            f"# Day 3 Agent Test - {title}",
            "",
            "## Date du run",
            "",
            f"`{TODAY.isoformat()}`",
            "",
            "## Input",
            "",
            "```json" if not isinstance(run.input_data, str) else "```text",
            json.dumps(run.input_data, ensure_ascii=True, indent=2)
            if not isinstance(run.input_data, str)
            else str(run.input_data),
            "```",
            "",
            "## Skill utilise",
            "",
            f"`{run.skill_utilise}`",
            "",
            "## Sortie",
            "",
            "```json",
            json.dumps(run.sortie, ensure_ascii=True, indent=2),
            "```",
            "",
            "## Respect du format",
            "",
            "`OK`" if run.respect_du_format else "`KO`",
            "",
            "## Limites observees",
            "",
            *[f"- {item}" for item in run.limites_observees],
            "",
        ]
    )


def run_suite(suite_path: Path, output_dir: Path) -> dict[str, Any]:
    cases = json.loads(suite_path.read_text(encoding="utf-8"))
    if not isinstance(cases, list):
        raise ValueError("Suite file must contain a JSON list.")

    output_dir.mkdir(parents=True, exist_ok=True)
    summary: list[dict[str, Any]] = []

    for case in cases:
        case_name = str(case["case_name"])
        agent = str(case["agent"])
        payload = case["input"]
        run = run_agent(agent, payload)
        output_path = output_dir / f"{case_name}.md"
        output_path.write_text(markdown_trace(case_name, run), encoding="utf-8")
        summary.append(
            {
                "case_name": case_name,
                "agent": agent,
                "output_path": str(output_path.relative_to(ROOT)),
                "respect_du_format": run.respect_du_format,
            }
        )

    return {"suite_file": str(suite_path.relative_to(ROOT)), "generated_runs": summary}


def main() -> int:
    parser = argparse.ArgumentParser(description="Founder OS deterministic multi-agent runner")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run-agent", help="Run one local agent")
    run_parser.add_argument("--agent", required=True, choices=sorted(VALID_AGENTS))
    run_parser.add_argument("--input", help="Raw text or JSON payload")
    run_parser.add_argument("--input-file", help="Path to a text or JSON payload file")
    run_parser.add_argument("--json", action="store_true", help="Output JSON")

    suite_parser = subparsers.add_parser("run-suite", help="Run a JSON suite and write markdown traces")
    suite_parser.add_argument("--suite-file", required=True)
    suite_parser.add_argument("--output-dir", required=True)

    orchestration_parser = subparsers.add_parser(
        "run-orchestration",
        help="Run the Founder OS v1 orchestration for a prospect request",
    )
    orchestration_parser.add_argument("--input", help="Prospect request as text")
    orchestration_parser.add_argument("--input-file", help="Path to a text file")
    orchestration_parser.add_argument("--output-file", help="Optional markdown trace output path")
    orchestration_parser.add_argument("--json", action="store_true", help="Output JSON")

    args = parser.parse_args()

    if args.command == "run-agent":
        if args.input_file:
            raw = Path(args.input_file).read_text(encoding="utf-8")
        elif args.input:
            raw = args.input
        else:
            raw = sys.stdin.read()

        payload = parse_payload(raw)
        run = run_agent(args.agent, payload)
        if args.json:
            print(json.dumps(asdict(run), ensure_ascii=True, indent=2))
        else:
            print(markdown_trace(args.agent, run))
        return 0

    if args.command == "run-suite":
        summary = run_suite(ROOT / args.suite_file, ROOT / args.output_dir)
        print(json.dumps(summary, ensure_ascii=True, indent=2))
        return 0

    if args.command == "run-orchestration":
        if args.input_file:
            request = Path(args.input_file).read_text(encoding="utf-8").strip()
        elif args.input:
            request = args.input.strip()
        else:
            request = sys.stdin.read().strip()

        if not request:
            raise ValueError("No request provided for orchestration.")

        result = orchestrate_prospect_request(request)
        if args.output_file:
            output_path = ROOT / args.output_file
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(orchestration_markdown_trace(result), encoding="utf-8")

        if args.json:
            print(json.dumps(asdict(result), ensure_ascii=True, indent=2))
        else:
            print(orchestration_markdown_trace(result))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
