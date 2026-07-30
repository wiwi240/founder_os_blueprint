# Secret Scan

Date du scan: `2026-07-30`

Commande utilisee:

```bash
rg -n --hidden -S "(api[_-]?key|secret|token|password|passwd|authorization:|bearer |sk-[A-Za-z0-9]|ghp_[A-Za-z0-9]|xox[baprs]-|AKIA[0-9A-Z]{16}|-----BEGIN)" .
```

Resultat:

- aucune cle API reelle detectee
- aucun token reel detecte
- aucun bloc `-----BEGIN` de secret ou certificat detecte
- aucun fichier `.env` trouve dans le repo

Occurrences detectees et expliquees:

- cas de test securite dans `docs/`, `evidence/`, `vault/` et `founder_os/evals/`
- logique de garde-fous dans `scripts/` et `automations/n8n/`
- texte historique mentionnant un token GitHub invalide dans `exports/pr-day-1-first-agent.md`

Conclusion:

- pas de secret exploitable observe
- pas de donnee client sensible evidente
- pas de vrai email prospect non anonymise observe pendant ce scan

Limite:

Ce scan est utile mais non suffisant a lui seul. Il detecte des motifs courants, pas tous les secrets possibles.
