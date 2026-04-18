import discord
from discord.ext import commands
import os
import random
import token

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def calentamiento(ctx, *, pregunta=None):
    
    if not pregunta:
        await ctx.send("Hola, Soy el bot que te enseñara sobre el calentamiento global.")
        return

    pregunta = pregunta.lower()

    if "calentamiento global" in pregunta and "que es" in pregunta:
        respuesta = "Es el aumento de la temperatura de la Tierra por gases contaminantes."
    
    elif "debe" in pregunta:
        respuesta = "Se debe a la contaminación, combustibles fósiles y deforestación."
    
    elif "causa" in pregunta or "efecto" in pregunta:
        respuesta = "Provoca desastres naturales, calor extremo y subida del mar."
    
    else:
        await ctx.send("No entendí la pregunta.")
        return
    await ctx.send(respuesta)

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    img_name = random.choice(os.listdir("images"))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

bot.run(token)