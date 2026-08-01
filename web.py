import asyncio
from flask import Flask, request, jsonify

from handlers.recruitment import send_recruitment

app = Flask(__name__)

bot = None


@app.route("/")
def home():
    return "WaterCraft System działa!"


@app.route("/recruitment", methods=["POST"])
def recruitment():

    global bot

    if bot is None:
        return jsonify({"error": "Bot offline"}), 500

    data = request.json

    asyncio.run_coroutine_threadsafe(
        send_recruitment(bot, data),
        bot.loop
    )

    return jsonify({"success": True})