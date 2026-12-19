
import discord
from discord.ext import commands
import random
import string

bot = commands.Bot(command_prefix='$', intents=discord.Intents.all())


# 1. Saudação personalizada
@bot.command()
async def hello(ctx):
    await ctx.send('Olá, ' + ctx.author.name + '! Seja bem-vindo!')


# 2. Gerador de senhas melhorado
def gen_pass(tamanho):
    letras_maiusculas = string.ascii_uppercase
    letras_minusculas = string.ascii_lowercase
    numeros = string.digits
    especiais = string.punctuation

    senha = [
        random.choice(letras_maiusculas),
        random.choice(letras_minusculas),
        random.choice(numeros),
        random.choice(especiais)
    ]

    todos = letras_maiusculas + letras_minusculas + numeros + especiais

    for i in range(tamanho - 4):
        senha.append(random.choice(todos))

    random.shuffle(senha)

    return ''.join(senha)


# 3. Comando para gerar senha com validação
@bot.command()
async def senha(ctx, tamanho: int):
    if tamanho < 6 or tamanho > 20:
        await ctx.send('A senha deve ter entre 6 e 20 caracteres!')
    else:
        senha_gerada = gen_pass(tamanho)
        await ctx.send('Sua senha gerada é: ' + senha_gerada)


# Token do bot
bot.run('seu token do discord aqui')


