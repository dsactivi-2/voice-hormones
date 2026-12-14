# Hermes-Plugin voice-hormones-lage

Gibt einem **Hermes-Agenten** (Nous Research) eine Gesprächslage, z. B. einem Telegram-Bot. Das ist etwas anderes als das Plugin `plugins/voice-hormones/`: Jenes bringt Coding-Agenten bei, voice-hormones einzubauen; dieses baut es in Hermes selbst ein.

**Stand:** Entwurf, gegen die Hermes-Doku gebaut (2026-12-13), in Hermes noch nicht getestet. Anleitung und Grenzen: `docs/EINBAU.md`, Abschnitt „Hermes-Agent“.

Kurz (ab 0.3.1):

```bash
hermes -p <profil> plugins install dsactivi-2/voice-hormones/integrations/hermes/voice-hormones-lage --no-enable
hermes -p <profil> plugins enable voice-hormones-lage
# in ~/.hermes/profiles/<profil>/.env:
#   VOICE_HORMONES_ENABLED=true
#   VOICE_HORMONES_PROFILE=recruiting_bs
```

Danach Hermes neu starten.

Der Code liegt mitgeliefert unter `_vendor/voice_hormones`. Nicht von Hand ändern: Er wird mit `bash scripts/hermes-vendor.sh` aus `src/` erzeugt, und ein Test prüft, dass beide gleich sind.
