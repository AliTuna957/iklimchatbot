import discord
from discord.ext import commands
import random 
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def yardim(ctx):
    await ctx.send("Size nasıl yardımcı olabilirim?")

@bot.command()
async def sinav_notlarim_hakkinda(ctx):
    await ctx.send("Sınav notlarınızı söyleyin ben size ona göre yardımcı olurum.")
    
@bot.command()
async def Fenim93_digerleri_100(ctx):
    await ctx.send("Bu not genellikle çoğu öğrencinin ortalamasının üstünde bir not ama Fen dersinde anlayamadığın konuyu belirleyip o konu hakkında soru çözebilirsin.") 

@bot.command()
async def Sagol_senin_bu_dusuncelerin_beni_mutlu_etti(ctx)
    await ctx.send("Teşekkürler ben sana burada yardımcı olmak için varım!")

@bot.command()
async def Bana_onerebilecegin_bir_video_oyunu_var_mi(ctx)
    await ctx.send("Önce sen bana hangi tür oyunlardan hoşlanırsın onu söyle bende ona göre karar veriyim.")

@bot.command()
async def Biraz_macera_birazda_araba_oyunlari(ctx)
    await ctx.send("Macera Kategorisi:1.Minecraft 2.Playstationdan Astro Bot 3.Super Mario Araba Oyunu Kategorisi:1.Need For Speed oyunları 2.Forza Horizon 3. Car parking Multiplayer")
@bot.command()
async def Senin_soyledigin_cogu_oyun_bende_var_ama_bende_olmayan_oyunlari_oynayacagim_tesekkurler(ctx)
    await ctx.send("Bu oyunlar çok popüler olduğu için seveceğini düşünüyorum")
@bot.command()
async def Populer_oyunlari_onermen_hosuma_gitti(ctx)
    await ctx.send("Ben senin için en iyilerini hazırlarım işim bu!")
@bot.command()
async def Metal_kola_kutusu(ctx)
    await ctx.send("Geri Dönüşebilir Atılacağı kutu: METAL")
@bot.command()
async def Islak_mendil(ctx)
    await ctx.send("Geri dönüştürülemez maalesef.")
@bot.command()
async def Pet_sise(ctx)
    await ctx.send("Geri Dönüşebilir Atılacağı kutu:PLASTİK")
@bot.command()
async def Balik_kilcigi(ctx)
    await ctx.send("Geri Dönüşebilir Atılacağı kutu:ORGANİK")
@bot.command()
async def strafor(ctx)
    await ctx.send("Geri dönüştürülemez maalesef.")
@bot.command()
async def izmarit(ctx)
    await ctx.send("Geri dönüştürülemez maalesef.")
@bot.command()
async def cop_olan_bir_kagit(ctx)
    await ctx.send("Geri Dönüşebilir Atılacağı kutu:KAĞIT")
@bot.command()
async def ayna(ctx)
    await ctx.send("Geri dönüştürülemez maalesef.")
@bot.command()
async def kirilmis_bardak(ctx)
    await ctx.send("Geri Dönüşebilir Atılacağı kutu:CAM")
@bot.command()
async def maske(ctx)
    await ctx.send("Geri dönüştürülemez maalesef.")
@bot.command()
async def moloz(ctx)
    await ctx.send("Geri dönüştürülemez maalesef.")
    
@bot.command()
async def mem(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)

 
    await ctx.send(file=pi,
                   
def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

bot.run("GİZLİ TOKEN BURAYA")
