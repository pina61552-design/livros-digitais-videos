# Livros Digitais - videos automaticos

Gera videos verticais (9:16) com capa, legendas grandes, voz e hashtags.
Tudo gratuito e de codigo aberto (Pillow, ffmpeg, edge-tts) a correr no GitHub Actions.

- Edita os textos em `scripts/roteiros.json`.
- Corre em Actions > "Gerar videos Livros Digitais" > Run workflow (ou todos os dias as 07:00 UTC).
- Os ficheiros ficam em Releases (video .mp4, capa .jpg e legenda .txt).
- Opcional: variavel `WHATSAPP_TEXTO` (Settings > Variables) com o teu numero.
