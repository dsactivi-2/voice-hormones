# Hermes-Plugin voice-hormones-lage

Gibt einem **Hermes-Agenten** (Nous Research) eine Gesprächslage, z. B. einem Telegram-Bot. Das ist etwas anderes als das Plugin `plugins/voice-hormones/`: Jenes bringt Coding-Agenten bei, voice-hormones einzubauen; dieses baut es in Hermes selbst ein.

**Stand:** Entwurf, gegen die Hermes-Doku gebaut (2026-12-13), in Hermes noch nicht getestet. Anleitung und Grenzen: `docs/EINBAU.md`, Abschnitt „Hermes-Agent“.

Kurz:

```bash
git clone https://github.com/dsactivi-2/voice-hormones ~/voice-hormones
ln -s ~/voice-hormones/integrations/hermes/voice-hormones-lage ~/.hermes/plugins/voice-hormones-lage
# in der Umgebung von Hermes:
#   VOICE_HORMONES_ENABLED=true
#   VOICE_HORMONES_PROFILE=recruiting_bs
hermes plugins validate ~/.hermes/plugins/voice-hormones-lage
hermes plugins enable voice-hormones-lage
```

Danach Hermes neu starten.
