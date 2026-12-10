"""Gera videos verticais (1080x1920) com capa, legendas grandes, voz e legenda+hashtags.
Tudo gratuito e de codigo aberto: Pillow + ffmpeg + edge-tts."""
import asyncio, json, os, subprocess, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
OUT = Path("saida"); OUT.mkdir(exist_ok=True)
TMP = Path("tmp"); TMP.mkdir(exist_ok=True)
WHATSAPP = os.environ.get("WHATSAPP_TEXTO", "WhatsApp: escreve-nos e recebe o pacote")
VOZ = os.environ.get("VOZ", "pt-PT-RaquelNeural")
PALETAS = [((20, 30, 80), (255, 190, 0)), ((90, 20, 60), (255, 220, 120)), ((10, 80, 70), (255, 240, 150))]

def fonte(tam):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, tam)
    return ImageFont.load_default()

def fundo(c1, c2):
    img = Image.new("RGB", (W, H), c1)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(c1[i] * (1 - t) + 10 * t) for i in range(3)))
    return img

def centrar(d, texto, y, tam, cor, sombra=True):
    f = fonte(tam)
    for linha in texto.split("\n"):
        w = d.textlength(linha, font=f)
        x = (W - w) / 2
        if sombra:
            d.text((x + 5, y + 5), linha, font=f, fill=(0, 0, 0))
        d.text((x, y), linha, font=f, fill=cor)
        y += int(tam * 1.25)
    return y

def cena(texto, paleta, n, total, rodape=True):
    c1, dest = paleta
    img = fundo(c1, dest)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([60, 140, W - 60, 220], 40, outline=dest, width=6)
    centrar(d, "LIVROS DIGITAIS", 150, 52, dest, sombra=False)
    linhas = texto.count("\n") + 1
    y0 = H // 2 - int(linhas * 130 * 0.5) - 100
    centrar(d, texto, y0, 120, (255, 255, 255))
    if rodape:
        d.rounded_rectangle([90, H - 380, W - 90, H - 200], 50, fill=dest)
        centrar(d, "Pede no WhatsApp", H - 340, 72, (20, 20, 20), sombra=False)
    # barra de progresso
    d.rectangle([0, H - 30, int(W * (n + 1) / total), H], fill=dest)
    return img

def capa(titulo, paleta):
    c1, dest = paleta
    img = fundo(c1, dest)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 330], fill=dest)
    centrar(d, "115 LIVROS", 70, 150, (20, 20, 20), sombra=False)
    centrar(d, "Pacote completo\npor apenas", 520, 100, (255, 255, 255))
    d.rounded_rectangle([50, 1020, W - 50, 1480], 120, fill=dest)
    centrar(d, "1000 Kz", 1130, 200, (20, 20, 20), sombra=False)
    centrar(d, "Romance • Aventura • Mistério\nFinanças • Desenvolvimento", 1620, 56, (255, 255, 255))
    return img

async def tts(fala, caminho):
    import edge_tts
    await edge_tts.Communicate(fala, VOZ).save(str(caminho))

def duracao(ficheiro):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(ficheiro)], capture_output=True, text=True)
    return float(r.stdout.strip())

def audio(fala, base):
    mp3 = TMP / f"{base}.mp3"
    try:
        asyncio.run(tts(fala, mp3))
        return mp3, duracao(mp3)
    except Exception as e:  # sem rede ou voz indisponivel: usa silencio
        print("aviso: voz indisponivel, a usar silencio:", e, file=sys.stderr)
        seg = max(2.5, len(fala) / 14)
        wav = TMP / f"{base}.wav"
        subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                        "-t", f"{seg}", str(wav)], check=True, capture_output=True)
        return wav, seg

def gerar(rot, idx):
    paleta = PALETAS[idx % len(PALETAS)]
    partes = []
    cenas = rot["cenas"]
    for i, c in enumerate(cenas):
        png = TMP / f"{rot['id']}_{i}.png"
        cena(c["texto"], paleta, i, len(cenas)).save(png)
        aud, dur = audio(c["fala"], f"{rot['id']}_{i}")
        seg = TMP / f"{rot['id']}_{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", str(png), "-i", str(aud),
                        "-t", f"{dur + 0.4:.2f}", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-r", "30", "-c:a", "aac", "-ar", "44100", "-ac", "2", "-shortest",
                        str(seg)], check=True, capture_output=True)
        partes.append(seg)
    lista = TMP / f"{rot['id']}.txt"
    lista.write_text("".join(f"file '{p.resolve()}'\n" for p in partes))
    video = OUT / f"{rot['id']}.mp4"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-c", "copy", str(video)], check=True, capture_output=True)
    capa(rot["id"], paleta).save(OUT / f"{rot['id']}_capa.jpg", quality=92)
    (OUT / f"{rot['id']}_legenda.txt").write_text(
        f"{rot['legenda']}\n\n{WHATSAPP}\n\n{rot['hashtags']}\n", encoding="utf-8")
    print("pronto:", video)

if __name__ == "__main__":
    dados = json.loads(Path("scripts/roteiros.json").read_text(encoding="utf-8"))
    alvo = sys.argv[1] if len(sys.argv) > 1 else None
    for i, r in enumerate(dados):
        if alvo in (None, r["id"]):
            gerar(r, i)
