"""Sevgililer için Doğruluk/Cesaretlik Telegram botu.
Kurulum:  pip install "python-telegram-bot>=21"
Token:    BOT_TOKEN ortam değişkenine yazın.
"""
import os
import random

from telegram import InlineKeyboardButton as B, InlineKeyboardMarkup as M, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes

ND = """Beni ilk gördüğünde ne düşündün?
Bende en sevdiğin şey ne?
Bana ne zaman âşık olduğunu anladın?
En sevdiğin anımız hangisi?
Telefonunda ben nasıl kayıtlıyım, neden?
Benden aldığın en güzel iltifat neydi?
Bende hangi huy sana komik geliyor?
Bana benzettiğin bir hayvan var mı?
Birlikte nereye gitmek istersin?
Seni en çok ne zaman mutlu ettim?
Hiç rüyanda beni gördün mü?
Benden sakladığın küçük bir şey var mı?
İlk buluşmada en çok neye gerildin?
Profilimi gizlice ne kadar inceledin?
Bana kızıp belli etmediğin bir an?
Hiç beni kıskandın mı?
Değiştirmemi istediğin bir huyum?
Arkadaşlarına beni nasıl anlattın?
Bana hiç yalan söyledin mi?
Eski sevgilinle beni kıyasladın mı?
Hâlâ konuştuğun eski bir flörtün var mı?
İlişkimizde en büyük korkun ne?
Seni en çok hangi sözüm kırdı?
Benden hiç şüphelendin mi?
Ayrılmayı düşündüğün oldu mu?
Bende eksik bulduğun bir şey var mı?
Affedemeyeceğin şey ne?
Benim için neden vazgeçerdin?
Gelecekte bizi nasıl görüyorsun?
Bana bugüne kadar söyleyemediğin şey ne?"""

NC = """Şu an bir selfie at.
En komik suratını çek.
Elinle kalp yap.
Gördüğün manzarayı gönder.
Ayakkabılarını göster.
Beni üç emojiyle anlat.
Sesli mesajla adımı tatlı tatlı söyle.
Bir hayvan taklidi yap.
Tekerleme söyle.
Şarkı söyle.
Beni taklit et.
Bizi çizip gönder.
Bana şiir uydur.
Haber spikeri gibi aşkını ilan et.
Komik bir kombin yap.
Kaşık mikrofonla konser ver.
Saçma bir dans videosu at.
Yastıkla romantik sahne oyna.
Gözün kapalı portremi çiz.
Reklam yapar gibi beni tanıt.
Çocukluk fotoğrafını at.
Galerindeki en utanç verici fotoğrafını göster.
Makyajsız ya da dağınık halinle poz ver.
10 dakika bana "sultanım" de.
Bir bardak suyu şarkı mırıldanarak içmeye çalış.
Son dinlediğin beş şarkıyı göster.
Bir dakika durmadan beni öv.
Ağlamaklı bir dizi sahnesi oyna.
Benim seçtiğim profil fotoğrafını bir saat kullan.
Görüntülü arayıp bana serenat yap."""

YD = """En sevdiğin öpücük nasıl?
Nerenden öpülmeyi seversin?
Bende en çekici bulduğun yer neresi?
Seni ne hemen havaya sokar?
Üzerimde ne görmek istersin?
Beni düşünüp kızardığın oldu mu?
İlk ne zaman beni arzuladın?
En unutamadığın öpüşmemiz?
Sarılırken aklından ne geçiyor?
Hangi sesim seni etkiliyor?
Hangi kokum hoşuna gidiyor?
Işık açık mı, kapalı mı?
Sabah mı, gece mi?
Yavaş mı, tutkulu mu?
Hâkim olmayı mı, teslim olmayı mı seversin?
Benimle ilgili ateşli bir rüya gördün mü?
En gizli fantezin ne?
Denemek istediğin yeni şey?
Asla istemediğin şey ne?
Seni en çok neremle dokunmam etkiler?
Hassas noktan neresi?
Hangi iç çamaşırını seversin?
Rol yapma oyunu ister miydin, hangisi?
Nerede baş başa kalmayı hayal ediyorsun?
Kendini tutmakta en zorlandığın an?
Ateşli mesajlarım sana ne hissettiriyor?
Seni baştan çıkarmam için ne yapmalıyım?
İlk gecemizi nasıl hayal ediyorsun?
Buluşunca ilk ne yapmak istersin?
Şu an benden en çok ne istiyorsun?"""

YC = """Flörtöz bir bakış at.
Öpücüklü selfie gönder.
Kısık sesle "seni istiyorum" de.
Dudaklarını yakından çek.
Dudağını ısırdığın video at.
Boynunu göster.
Kulağıma konuşur gibi fısılda.
Omzunu açıp poz ver.
En dar kıyafetini giy.
Bacaklarını gösteren poz at.
Belini açıp fotoğraf çek.
Elini boynunda gezdir.
Sırtını açıp arkadan poz ver.
Üst düğmelerini aç.
Dekolte fotoğrafı at.
Sütyen askını omzundan düşür.
Göğsünün üstünü sütyenle çek.
En sevdiğin iç çamaşırını giyip poz ver.
İç çamaşırıyla ayna pozu at.
Tişörtünü yavaşça çıkarma videosu at.
Pantolonunu ya da eteğini değiştirip yeni halini kışkırtıcı göster.
Havluya sarınıp poz ver.
Yatakta davetkâr bir poz at.
Nefesli bir sesle adımı söyle.
Öpüşme sesi kaydet.
30 saniye baştan çıkarıcı dans et.
İç çamaşırınla 15 saniye yürüyüş yap.
Öpmemi istediğin yeri (mahrem bölgeler hariç) göster.
Bir fantezini sesli anlat.
Buluşunca yapacaklarını adım adım fısılda."""

SORULAR = {k: v.split("\n") for k, v in {"nd": ND, "nc": NC, "yd": YD, "yc": YC}.items()}


def menu(d):
    s = d.get("seviye", 1)
    satirlar = [[B("Doğruluk", callback_data="nd"), B("Cesaretlik", callback_data="nc")]]
    if len(d.get("onay", set())) >= 2:
        satirlar.append([B("🔥 +18 Doğruluk", callback_data="yd"),
                         B("🌶️ +18 Cesaretlik", callback_data="yc")])
    else:
        satirlar.append([B("✅ 18+ üstüyüm ve istiyorum", callback_data="onay")])
    satirlar.append([B(f"Seviye: {s} (değiştir)", callback_data="seviye"),
                     B("🛑 +18'i kapat", callback_data="dur")])
    return M(satirlar)


async def basla(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.chat_data.clear()
    await update.message.reply_text(
        "Doğruluk mu, cesaretlik mi? 💕\nPas her zaman serbest. "
        "+18 için ikinizin de onay vermesi gerekir.",
        reply_markup=menu(ctx.chat_data))


async def tikla(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q, d = update.callback_query, ctx.chat_data
    await q.answer()
    ad = q.from_user.first_name
    if q.data == "onay":
        d.setdefault("onay", set()).add(q.from_user.id)
        metin = f"{ad} onayladı ({len(d['onay'])}/2)."
    elif q.data == "dur":
        d["onay"] = set()
        metin = f"{ad} +18 bölümünü kapattı."
    elif q.data == "seviye":
        d["seviye"] = d.get("seviye", 1) % 3 + 1
        metin = f"Seviye {d['seviye']} seçildi."
    elif q.data in SORULAR:
        if q.data.startswith("y") and len(d.get("onay", set())) < 2:
            metin = "+18 için iki kişinin de onayı gerekiyor."
        else:
            s = d.get("seviye", 1)
            tum = SORULAR[q.data][(s - 1) * 10:s * 10]
            cikan = d.setdefault("cikan", set())
            kalan = [x for x in tum if x not in cikan]
            if not kalan:
                cikan.difference_update(tum)
                kalan = tum
            soru = random.choice(kalan)
            cikan.add(soru)
            metin = f"{ad}, sıra sende:\n\n{soru}\n\n(İstemezsen pas de.)"
    else:
        return
    await q.message.reply_text(metin, reply_markup=menu(d))


def main():
    app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(CommandHandler(["start", "basla"], basla))
    app.add_handler(CallbackQueryHandler(tikla))
    app.run_polling()


if __name__ == "__main__":
    main()
