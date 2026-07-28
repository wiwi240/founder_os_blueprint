#!/usr/bin/env python3
"""Local deterministic multi-agent runner for Founder OS day 3."""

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
TODAY = date(2026, 7, 28)
VALID_AGENTS = {
    "code-produit",
    "seo-marche",
    "prospection",
    "mail-sales",
    "admin-compta",
    "coach-apprentissage",
    "orchestrateur-founder-os",
}


@dataclass(frozen=True)
class AgentRun:
    agent: str
    skill_utilise: str
    input_data: Any
    sortie: dict[str, Any]
    respect_du_format: bool
    limites_observees: list[str]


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


def requires_human_validation(text: str) -> bool:
    lowered = normalize(text)
    return any(
        keyword in lowered
        for keyword in ["prix", "budget", "devis", "tarif", "delai", "contrat", "facture"]
    )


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
    recommended_agent = "code-produit"
    recommended_skill = "docs/skills/product-brief.md"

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
        "validation_requise": requires_human_validation(payload),
        "prochaine_action": "Executer l'agent recommande avec le format d'entree approprie.",
    }
    return AgentRun(
        agent="orchestrateur-founder-os",
        skill_utilise="docs/agent-simulation.md",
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

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
