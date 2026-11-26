"""
============================================================
⚡ ULTRA PERFECT BOT v8.2 ⚡
============================================================
"""

import asyncio
import random
import time
import os
import sys
import json
import re
import logging
from datetime import datetime, timedelta
from telethon import TelegramClient, events
from telethon.tl.functions.channels import InviteToChannelRequest
from telethon.tl.types import ChatAdminRights
from telethon import Button

# ===================== IMPORTANT MODULES =====================
# Comment out telegram imports if not needed
# import telebot
# from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
# from telegram.ext import Updater, CommandHandler, CallbackContext, MessageHandler, filters

PORT = int(os.environ.get('PORT', '8080'))

# Ensure unbuffered logs on Railway / cloud platforms
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)

# Animation Frames
def print_start_animation():
    if os.environ.get("RAILWAY_ENVIRONMENT") or not sys.stdout.isatty():
        print("⚡ ULTRA PERFECT BOT v8.2 - STARTING ⚡")
        return

    animation = [
        """
╔══════════════════════════════════════════════════╗
║              ⚡ ULTRA PERFECT BOT ⚡              ║
║               v8.2 - SUPER CHARGED               ║
╚══════════════════════════════════════════════════╝
""",
        """
╔══════════════════════════════════════════════════╗
║              🚀 ULTRA LAUNCH INITIATED 🚀         ║
║              LOADING POWER CORE...               ║
╚══════════════════════════════════════════════════╝
""",
        """
╔══════════════════════════════════════════════════╗
║              ⚡ ENERGY LEVEL: MAX ⚡              ║
║              SYSTEMS ONLINE                     ║
╚══════════════════════════════════════════════════╝
""",
        """
╔══════════════════════════════════════════════════╗
║              🔥 ULTRA BOT ACTIVE 🔥             ║
║              READY FOR ACTION!                  ║
╚══════════════════════════════════════════════════╝
"""
    ]
    
    for frame in animation:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(frame)
        time.sleep(0.3)

# ===================== SANG MATA FUNCTIONS =====================
def ran_date():
    """Generate random date for SangMata"""
    start = datetime.now()
    end = start + timedelta(days=-300)
    random_date = start + (end - start) * random.random()
    return random_date.strftime("%d/%m/%Y %I:%M:%S")

def logg(m):
    """Log messages for SangMata"""
    # This would forward to owner in actual implementation
    pass

class SangMataBot:
    def __init__(self):
        self.user_history = {}
        self.name_history = {}
        self.username_history = {}
    
    def add_user_history(self, user_id, name, username):
        """Add user history to database"""
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Name history
        if user_id not in self.name_history:
            self.name_history[user_id] = []
        self.name_history[user_id].append({
            "name": name,
            "timestamp": current_time,
            "date": ran_date()
        })
        
        # Username history
        if username:
            if user_id not in self.username_history:
                self.username_history[user_id] = []
            self.username_history[user_id].append({
                "username": username,
                "timestamp": current_time,
                "date": ran_date()
            })
    
    def get_name_history(self, user_id):
        """Get name history for a user"""
        if user_id in self.name_history:
            return self.name_history[user_id]
        return None
    
    def get_username_history(self, user_id):
        """Get username history for a user"""
        if user_id in self.username_history:
            return self.username_history[user_id]
        return None

# ===================== ULTRA BOT FUNCTIONS =====================
# Create admin file if it doesn't exist
def create_admin_file():
    admin_file = "admins.json"
    if not os.path.exists(admin_file):
        default_admins = {
            "admins": [
                8900417837,
                5286579067
            ]
        }
        with open(admin_file, 'w') as f:
            json.dump(default_admins, f, indent=4)
    return admin_file

def load_admins():
    admin_file = create_admin_file()
    try:
        with open(admin_file, 'r') as f:
            data = json.load(f)
            return set(data.get("admins", [8900417837]))
    except:
        return {8900417837}

def save_admins(admins):
    admin_file = "admins.json"
    with open(admin_file, 'w') as f:
        json.dump({"admins": list(admins)}, f, indent=4)

def create_blocked_file():
    blocked_file = "blocked_users.json"
    if not os.path.exists(blocked_file):
        with open(blocked_file, 'w') as f:
            json.dump({"blocked": []}, f, indent=4)
    return blocked_file

def load_blocked_users():
    blocked_file = create_blocked_file()
    try:
        with open(blocked_file, 'r') as f:
            data = json.load(f)
            return set(data.get("blocked", []))
    except:
        return set()

def save_blocked_users(blocked_users):
    blocked_file = "blocked_users.json"
    with open(blocked_file, 'w') as f:
        json.dump({"blocked": list(blocked_users)}, f, indent=4)

# START IMAGES
START_IMAGES = [
    "https://i.ibb.co/1f6KVKBN/SHADOW-PFP-7.jpg",
    "https://i.ibb.co/QFwXHKCT/SHADOW-PFP-18.jpg",
    "https://i.ibb.co/FkvXJWT4/SHADOW-PFP-19.jpg",
    "https://i.ibb.co/zTN98jhJ/shadow-pfp-21.jpg",
    "https://i.ibb.co/hx9fdPKh/shadow-pfp-15.jpg",
    "https://i.ibb.co/zW3PrLvp/shadow-pfp-16.jpg",
    "https://i.ibb.co/chkBnzTp/shadow-pfp-17.jpg"
]

# SETTINGS
MAX_PER_RUN = 10000000000000000
DELAY_SECONDS = 0.1  # Increased for stability
TAG_DELAY = 0.01

# CONFIGURATION (supports Railway environment variables with local fallbacks)
API_ID = int(os.environ.get("API_ID", 33366736))
API_HASH = os.environ.get("API_HASH", "3cdd9d57996df6a3aa8f551913bc1fd9")
OWNER_ID = int(os.environ.get("OWNER_ID", 5286579067))

_env_tokens = os.environ.get("BOT_TOKENS") or os.environ.get("BOT_TOKEN", "")
if _env_tokens.strip():
    BOT_TOKENS = [t.strip() for t in re.split(r"[\s,]+", _env_tokens.strip()) if t.strip()]
else:
    BOT_TOKENS = [
        "9248557355:AAEhEtmuVAYU1US1roJpjf9iaGzXV_py24k",
        "9246858830:AAHhgbiG5-bt0sOFmnhPDNGBjRa7xmkpdZU",
        "9159772780:AAEJZiuDayjehMjX0hbo97k18pTpKTxMMxc",
        "9068516640:AAHg9n5xSzDJmg7JkU7V5x1mo2O4TTcnTX0",
        "9067954272:AAFDNDHCcfkORdRllkkI3SX2MZswhkfPMIU",
        "9126710955:AAGhrK4pTkBVbAwQ_a7NVwCKJB04WZscu54",
        "8885737858:AAFFLDGnfHsMBOIVE5KylC9JT7euHlkkVzA",
        "9112684186:AAHIM-G_Kafwomxr2SwIiqgLt5wJ5Bbgnrw",
        "9122714535:AAHK4v55ppldU9hytH5WGg9sMyPzGIhdFsU",
    ]

BOT_EMOJIS = {
    1: ["🖕", "💢", "👊", "💥", "🔥"],
    2: ["🤡", "🎭", "🃏", "👺", "💀"],  
    3: ["😈", "👿", "💀", "🦇", "⚡"],
    4: ["👻", "💫", "✨", "🌟", "☄️"],
    5: ["🐉", "🦁", "🐺", "🦅", "⚔️"],
    6: ["💎", "👑", "🏆", "⭐", "🎯"],
    7: ["🎭", "🎪", "🔥", "⚡", "💥"],
}

MESSAGE_DATABASE = {
    "boys_roast": [
        "🤩💥🔥🔥uL   TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    "a𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " k𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔!",
    "𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗕𝗘𝗗 𝗣𝗘𝗛𝗜 𝗠𝗨𝗧𝗛 𝗗𝗜𝗔 💦💦💦💦",
    "𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𓄂𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
"𝗧𝗘𝗥𝗜 𝗥Æ𝗡𝗗𝗜 𝗠𝗔́𝗔̀ 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗕𝗔𝗛𝗘𝗡 𝗞𝗘 𝗟𝗢𝗗𝗘𝗘𝗘𝗘𝗘 🤩🥳😳",
 "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗞𝗛𝗨𝗟𝗘 𝗕𝗔𝗝𝗔𝗥 𝗠𝗘 𝗖𝗛𝗢𝗗 𝗗𝗔𝗟𝗔 🤣🤣💋",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘𝗜 𝗦𝗨𝗗𝗢 𝗟𝗔𝗚𝗔 𝗞𝗘 𝗕𝗜𝗚𝗦𝗣𝗔𝗠 𝗟𝗔𝗚𝗔 𝗞𝗘 9999 𝗙𝗨𝗖𝗞 𝗟𝗔𝗚𝗔𝗔 𝗗𝗨 🤩🥳🔥",
 "𝗕𝗘𝗧𝗘 𝗧𝗨 𝗕𝗔𝗔𝗣 𝗦𝗘 𝗟𝗘𝗚𝗔 𝗣𝗔𝗡𝗚𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗞𝗢 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 𝗞𝗔𝗥𝗞𝗘 𝗡𝗔𝗡𝗚𝗔 💦💋",
 "𝗦𝗛𝗔𝗥𝗔𝗠 𝗔𝗔 𝗚𝗬𝗜 𝗛𝗔𝗜 𝗧𝗢 𝗡𝗔𝗭𝗥𝗘𝗡 𝗝𝗛𝗨𝗞𝗔 𝗟𝗜𝗝𝗜𝗬𝗘 𝗢𝗥 𝗔𝗚𝗔𝗥 𝗟𝗨𝗡𝗗 𝗠𝗘 𝗗𝗔𝗠 𝗡𝗛𝗜 𝗧𝗢 𝗦𝗛𝗜𝗟𝗔𝗝𝗘𝗘𝗧 𝗞𝗛𝗔 𝗟𝗜𝗝𝗜𝗬𝗘...🤣😂😂",
"𓄂𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗦𝗨𝗡 𝗦𝗨𝗡 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗝𝗛𝗔𝗡𝗧𝗢 𝗞𝗘 𝗦𝗢𝗨𝗗𝗔𝗚𝗔𝗥 𝗔𝗣𝗡𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗡𝗨𝗗𝗘𝗦 𝗕𝗛𝗘𝟑 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗢 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗞𝗨𝗧𝗧𝗘 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘 😂👻🔥",
"𝗧𝗘𝗥𝗜 𝗠𝗔𝗨𝗦𝗜 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗜𝗡𝗗𝗜𝗔𝗡 𝗥𝗔𝗜𝗟𝗪𝗔𝗬 🚂💥😂",
"t𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗛𝗢𝗗 𝗞𝗘 𝗨𝗦𝗠𝗘 𝗖𝗬𝗟𝗜𝗡𝗗𝗘𝗥 ⛽️ 𝗙𝗜𝗧 𝗞𝗔𝗥𝗞𝗘 𝗨𝗦𝗠𝗘𝗘 𝗗𝗔𝗟 𝗠𝗔𝗞𝗛𝗔𝗡𝗜 𝗕𝗔𝗡𝗔𝗨𝗡𝗚𝗔𝗔𝗔🤩👊🔥",
"𝗦𝗣𝗘𝗘𝗗 𝗟𝗔𝗔𝗔 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 💋💦🤣",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗔 𝗚𝗥𝗢𝗨𝗣 𝗩𝗔𝗔𝗟𝗢𝗡 𝗦𝗔𝗔𝗧𝗛 𝗠𝗜𝗟𝗞𝗘 𝗚𝗔𝗡𝗚 𝗕𝗔𝗡𝗚 𝗞𝗥𝗨𝗡𝗚𝗔🙌🏻☠️",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗘 𝗦𝗔𝗔𝗧𝗛 𝗟𝗨𝗗𝗢 𝗞𝗛𝗘𝗟𝗧𝗘 𝗞𝗛𝗘𝗟𝗧𝗘 𝗨𝗦𝗞𝗘 𝗠𝗨𝗛 𝗠𝗘 𝗔𝗣𝗡𝗔 𝗟𝗢𝗗𝗔 𝗗𝗘 𝗗𝗨𝗡𝗚𝗔☝🏻☝🏻😬",
"𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗚𝗜𝗧𝗛𝗨𝗕 𝗗𝗔𝗟 𝗞𝗘 𝗔𝗣𝗡𝗔 𝗕𝗢𝗧 𝗛𝗢𝗦𝗧 𝗞𝗔𝗥𝗨𝗡𝗚𝗔𝗔 🤩👊👤😍",
"𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗘𝗥𝗔 𝗟𝗨𝗡𝗗 𝗞𝗔𝗔𝗟𝗔",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 ", 
"𝐭𝐞𝐫𝐢 𝐯𝐚𝐡𝐞𝐞𝐧 𝐤𝐨 𝐚𝐩𝐧𝐞 𝐥𝐮𝐧𝐝 𝐩𝐫 𝐢𝐭𝐧𝐚 𝐣𝐡𝐮𝐥𝐚𝐚𝐮𝐧𝐠𝐚 𝐤𝐢 𝐣𝐡𝐮𝐥𝐭𝐞 𝐣𝐡𝐮𝐥𝐭𝐞 𝐡𝐢 𝐛𝐚𝐜𝐡𝐚 𝐩𝐚𝐢𝐝𝐚 𝐤𝐫 𝐝𝐞𝐠𝐢 💦💋",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞 ꜱ𝐜𝐨𝐨𝐭𝐞𝐫 𝐝𝐚𝐚𝐥 𝐝𝐮𝐠𝐚👅",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐚 𝐛𝐞𝐝 𝐩𝐞𝐡𝐢 𝐦𝐮𝐭𝐡 𝐝𝐢𝐚 💦💦💦💦",
    " 𝐚𝐫𝐞 𝐫𝐞 𝐦𝐞𝐫𝐞 𝐛𝐞𝐭𝐞 𝐤𝐲𝐨𝐮𝐧 ꜱ𝐩𝐞𝐞𝐝 𝐩𝐚𝐤𝐚𝐝 𝐧𝐚 𝐩𝐚𝐚𝐚 𝐫𝐚𝐡𝐚 𝐚𝐩𝐧𝐞 𝐛𝐚𝐚𝐩 𝐤𝐚 𝐡𝐚𝐡𝐚𝐡🤣🤣",
    " MALUM NA PHR KESE LETA HU M TERI MA KI CHUT TAPA TAPPPPP",
    " 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐚 𝐢𝐭𝐧𝐚 𝐜𝐡𝐨𝐝𝐮𝐧𝐠𝐚 𝐤𝐢 𝐭𝐮 𝐜𝐚𝐡 𝐤𝐞 𝐛𝐡𝐢 𝐰𝐨 𝐦𝐚ꜱ𝐭 𝐜𝐡𝐮𝐝𝐚𝐢 ꜱ𝐞 𝐝𝐮𝐫 𝐧𝐡𝐢 𝐣𝐚 𝐩𝐚𝐲𝐞𝐠𝐚𝐚 😏😏🤩😍",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐠𝐢𝐭𝐡𝐮𝐛 𝐝𝐚𝐥 𝐤𝐞 𝐚𝐩𝐧𝐚 𝐛𝐨𝐭 𝐡𝐨ꜱ𝐭 𝐤𝐚𝐫𝐮𝐧𝐠𝐚𝐚 🤩👊👤😍",
    " 𝐭𝐞𝐫𝐢 𝐛𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐮𝐭 𝐤𝐚𝐚𝐥𝐢🙁🤣💥",
    "𝐠𝐚𝐥𝐢 𝐠𝐚𝐥𝐢 𝐦𝐞 𝐫𝐞𝐡𝐭𝐚 𝐡𝐞 ꜱ𝐚𝐧𝐝 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝 𝐝𝐚𝐥𝐚 𝐨𝐫 𝐛𝐚𝐧𝐚 𝐝𝐢𝐚 𝐫𝐚𝐧𝐝 🤤🤣",
    " 𝐫𝐚𝐧𝐝𝐢𝐤𝐞 𝐛𝐚𝐜𝐡𝐡𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝𝐮 𝐜𝐡𝐚𝐥 𝐧𝐢𝐤𝐚𝐥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐚𝐩𝐩𝐥𝐞 𝐤𝐚 𝟏𝟖𝐰 𝐰𝐚𝐥𝐚 𝐜𝐡𝐚𝐫𝐠𝐞𝐫 🔥🤩",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    " 𝐭𝐞𝐫𝐢 𝐦𝐮𝐦𝐦𝐲 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐭𝐞𝐫𝐞 𝐥𝐚𝐧𝐝 𝐤𝐨 𝐝𝐚𝐥 𝐤𝐞 𝐤𝐚𝐚𝐭 𝐝𝐮𝐧𝐠𝐚 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝 🔪😂🔥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐡𝐚𝐢𝐫 𝐝𝐫𝐲𝐞𝐫 𝐜𝐡𝐚𝐥𝐚 𝐝𝐮𝐧𝐠𝐚𝐚💥🔥🔥",
    "ꜱ𝐮𝐚𝐫 𝐤𝐞 𝐩𝐢𝐥𝐥𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 ꜱ𝐚𝐝𝐚𝐤 𝐩𝐫 𝐥𝐢𝐭𝐚𝐤𝐞 𝐜𝐡𝐨𝐝 𝐝𝐮𝐧𝐠𝐚 😂😆🤤",
    " 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐁𝐇𝐎𝐒𝐃𝐄 𝐌𝐄 𝐀𝐂 𝐋𝐀𝐆𝐀 𝐃𝐔𝐍𝐆𝐀 𝐒𝐀𝐀𝐑𝐈 𝐆𝐀𝐑𝐌𝐈 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐀𝐘𝐄𝐆𝐈",
    " 𝗧𝗘𝗥𝗜 𝗕𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 𝗨𝗦𝗘𝗥𝗕𝗢𝗧 𝗟𝗔𝗚𝗔𝗔𝗨𝗡𝗚𝗔 𝗦𝗔𝗦𝗧𝗘 𝗦𝗣𝗔𝗠 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘",
    "𝐓𝐄𝐑𝐈 𝐌𝐔𝐌𝐌𝐘 𝐀𝐔𝐑 𝐁𝐀𝐇𝐄𝐍 𝐊𝐎 𝐃𝐀𝐔𝐃𝐀 𝐃𝐀𝐔𝐃𝐀 𝐍𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐔𝐍𝐊𝐄 𝐍𝐎 𝐁𝐎𝐋𝐍𝐄 𝐏𝐄 𝐁𝐇𝐈 𝐋𝐀𝐍𝐃 𝐆𝐇𝐔𝐒𝐀 𝐃𝐔𝐍𝐆𝐀 𝐀𝐍𝐃𝐄𝐑 𝐓𝐀𝐊 😎😎🤣🔥",
    "�𝐞𝐫𝐢 𝐠𝐟 𝐡𝐞 𝐛𝐚𝐝𝐢 ꜱ𝐞𝐱𝐲 𝐮ꜱ𝐤𝐨 𝐩𝐢𝐥𝐚𝐤𝐞 𝐜𝐡𝐨𝐨𝐝𝐞𝐧𝐠𝐞 𝐩𝐞𝐩ꜱ𝐢",
    " 𝐭𝐞𝐫𝐚 𝐩𝐞𝐡𝐥𝐚 𝐛𝐚𝐚𝐩 𝐡𝐮 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝",
    " 𝐓𝐎𝐇𝐀𝐑 𝐁𝐀𝐇𝐈𝐍 𝐂𝐇𝐎𝐃𝐔 𝐁𝐁𝐀𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐖𝐃𝐄 𝐔𝐒𝐌𝐄 𝐌𝐈𝐓𝐓𝐈 𝐃𝐀𝐋 𝐊𝐄 𝐂𝐄𝐌𝐄𝐍𝐓 𝐒𝐄 𝐁𝐇𝐀𝐑 𝐃𝐔 🏠🤢🤩💥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗞𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
    " 𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "⏤ 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "⏤͟  𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    " 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "u@   SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "😍👊💥up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA",
    "uW   TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI",
    "uF   SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "ui   APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    " TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uV   TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "u|   TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "uM   TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋�I   GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣�",
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA�;KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA� MADARXHODDDz TERIUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER�NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF   TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC   TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV   TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "uE   TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "ub   TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "u]   TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "u   TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "ui   TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "ug   TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uZ   SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "uZ   TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "u,   TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    ],
    "girls_roast": [
       "🤩💥🔥🔥uL   TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    "a𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " k𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔!",
    "𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗕𝗘𝗗 𝗣𝗘𝗛𝗜 𝗠𝗨𝗧𝗛 𝗗𝗜𝗔 💦💦💦💦",
    "𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𓄂𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
"𝗧𝗘𝗥𝗜 𝗥Æ𝗡𝗗𝗜 𝗠𝗔́𝗔̀ 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗕𝗔𝗛𝗘𝗡 𝗞𝗘 𝗟𝗢𝗗𝗘𝗘𝗘𝗘𝗘 🤩🥳😳",
 "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗞𝗛𝗨𝗟𝗘 𝗕𝗔𝗝𝗔𝗥 𝗠𝗘 𝗖𝗛𝗢𝗗 𝗗𝗔𝗟𝗔 🤣🤣💋",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘𝗜 𝗦𝗨𝗗𝗢 𝗟𝗔𝗚𝗔 𝗞𝗘 𝗕𝗜𝗚𝗦𝗣𝗔𝗠 𝗟𝗔𝗚𝗔 𝗞𝗘 9999 𝗙𝗨𝗖𝗞 𝗟𝗔𝗚𝗔𝗔 𝗗𝗨 🤩🥳🔥",
 "𝗕𝗘𝗧𝗘 𝗧𝗨 𝗕𝗔𝗔𝗣 𝗦𝗘 𝗟𝗘𝗚𝗔 𝗣𝗔𝗡𝗚𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗞𝗢 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 𝗞𝗔𝗥𝗞𝗘 𝗡𝗔𝗡𝗚𝗔 💦💋",
 "𝗦𝗛𝗔𝗥𝗔𝗠 𝗔𝗔 𝗚𝗬𝗜 𝗛𝗔𝗜 𝗧𝗢 𝗡𝗔𝗭𝗥𝗘𝗡 𝗝𝗛𝗨𝗞𝗔 𝗟𝗜𝗝𝗜𝗬𝗘 𝗢𝗥 𝗔𝗚𝗔𝗥 𝗟𝗨𝗡𝗗 𝗠𝗘 𝗗𝗔𝗠 𝗡𝗛𝗜 𝗧𝗢 𝗦𝗛𝗜𝗟𝗔𝗝𝗘𝗘𝗧 𝗞𝗛𝗔 𝗟𝗜𝗝𝗜𝗬𝗘...🤣😂😂",
"𓄂𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗦𝗨𝗡 𝗦𝗨𝗡 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗝𝗛𝗔𝗡𝗧𝗢 𝗞𝗘 𝗦𝗢𝗨𝗗𝗔𝗚𝗔𝗥 𝗔𝗣𝗡𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗡𝗨𝗗𝗘𝗦 𝗕𝗛𝗘𝟑 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗢 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗞𝗨𝗧𝗧𝗘 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘 😂👻🔥",
"𝗧𝗘𝗥𝗜 𝗠𝗔𝗨𝗦𝗜 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗜𝗡𝗗𝗜𝗔𝗡 𝗥𝗔𝗜𝗟𝗪𝗔𝗬 🚂💥😂",
"t𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗛𝗢𝗗 𝗞𝗘 𝗨𝗦𝗠𝗘 𝗖𝗬𝗟𝗜𝗡𝗗𝗘𝗥 ⛽️ 𝗙𝗜𝗧 𝗞𝗔𝗥𝗞𝗘 𝗨𝗦𝗠𝗘𝗘 𝗗𝗔𝗟 𝗠𝗔𝗞𝗛𝗔𝗡𝗜 𝗕𝗔𝗡𝗔𝗨𝗡𝗚𝗔𝗔𝗔🤩👊🔥",
"𝗦𝗣𝗘𝗘𝗗 𝗟𝗔𝗔𝗔 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 💋💦🤣",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗔 𝗚𝗥𝗢𝗨𝗣 𝗩𝗔𝗔𝗟𝗢𝗡 𝗦𝗔𝗔𝗧𝗛 𝗠𝗜𝗟𝗞𝗘 𝗚𝗔𝗡𝗚 𝗕𝗔𝗡𝗚 𝗞𝗥𝗨𝗡𝗚𝗔🙌🏻☠️",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗘 𝗦𝗔𝗔𝗧𝗛 𝗟𝗨𝗗𝗢 𝗞𝗛𝗘𝗟𝗧𝗘 𝗞𝗛𝗘𝗟𝗧𝗘 𝗨𝗦𝗞𝗘 𝗠𝗨𝗛 𝗠𝗘 𝗔𝗣𝗡𝗔 𝗟𝗢𝗗𝗔 𝗗𝗘 𝗗𝗨𝗡𝗚𝗔☝🏻☝🏻😬",
"𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗚𝗜𝗧𝗛𝗨𝗕 𝗗𝗔𝗟 𝗞𝗘 𝗔𝗣𝗡𝗔 𝗕𝗢𝗧 𝗛𝗢𝗦𝗧 𝗞𝗔𝗥𝗨𝗡𝗚𝗔𝗔 🤩👊👤😍",
"𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗘𝗥𝗔 𝗟𝗨𝗡𝗗 𝗞𝗔𝗔𝗟𝗔",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 ", 
"𝐭𝐞𝐫𝐢 𝐯𝐚𝐡𝐞𝐞𝐧 𝐤𝐨 𝐚𝐩𝐧𝐞 𝐥𝐮𝐧𝐝 𝐩𝐫 𝐢𝐭𝐧𝐚 𝐣𝐡𝐮𝐥𝐚𝐚𝐮𝐧𝐠𝐚 𝐤𝐢 𝐣𝐡𝐮𝐥𝐭𝐞 𝐣𝐡𝐮𝐥𝐭𝐞 𝐡𝐢 𝐛𝐚𝐜𝐡𝐚 𝐩𝐚𝐢𝐝𝐚 𝐤𝐫 𝐝𝐞𝐠𝐢 💦💋",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞 ꜱ𝐜𝐨𝐨𝐭𝐞𝐫 𝐝𝐚𝐚𝐥 𝐝𝐮𝐠𝐚👅",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐚 𝐛𝐞𝐝 𝐩𝐞𝐡𝐢 𝐦𝐮𝐭𝐡 𝐝𝐢𝐚 💦💦💦💦",
    " 𝐚𝐫𝐞 𝐫𝐞 𝐦𝐞𝐫𝐞 𝐛𝐞𝐭𝐞 𝐤𝐲𝐨𝐮𝐧 ꜱ𝐩𝐞𝐞𝐝 𝐩𝐚𝐤𝐚𝐝 𝐧𝐚 𝐩𝐚𝐚𝐚 𝐫𝐚𝐡𝐚 𝐚𝐩𝐧𝐞 𝐛𝐚𝐚𝐩 𝐤𝐚 𝐡𝐚𝐡𝐚𝐡🤣🤣",
    " MALUM NA PHR KESE LETA HU M TERI MA KI CHUT TAPA TAPPPPP",
    " 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐚 𝐢𝐭𝐧𝐚 𝐜𝐡𝐨𝐝𝐮𝐧𝐠𝐚 𝐤𝐢 𝐭𝐮 𝐜𝐚𝐡 𝐤𝐞 𝐛𝐡𝐢 𝐰𝐨 𝐦𝐚ꜱ𝐭 𝐜𝐡𝐮𝐝𝐚𝐢 ꜱ𝐞 𝐝𝐮𝐫 𝐧𝐡𝐢 𝐣𝐚 𝐩𝐚𝐲𝐞𝐠𝐚𝐚 😏😏🤩😍",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐠𝐢𝐭𝐡𝐮𝐛 𝐝𝐚𝐥 𝐤𝐞 𝐚𝐩𝐧𝐚 𝐛𝐨𝐭 𝐡𝐨ꜱ𝐭 𝐤𝐚𝐫𝐮𝐧𝐠𝐚𝐚 🤩👊👤😍",
    " 𝐭𝐞𝐫𝐢 𝐛𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐮𝐭 𝐤𝐚𝐚𝐥𝐢🙁🤣💥",
    "𝐠𝐚𝐥𝐢 𝐠𝐚𝐥𝐢 𝐦𝐞 𝐫𝐞𝐡𝐭𝐚 𝐡𝐞 ꜱ𝐚𝐧𝐝 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝 𝐝𝐚𝐥𝐚 𝐨𝐫 𝐛𝐚𝐧𝐚 𝐝𝐢𝐚 𝐫𝐚𝐧𝐝 🤤🤣",
    " 𝐫𝐚𝐧𝐝𝐢𝐤𝐞 𝐛𝐚𝐜𝐡𝐡𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝𝐮 𝐜𝐡𝐚𝐥 𝐧𝐢𝐤𝐚𝐥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐚𝐩𝐩𝐥𝐞 𝐤𝐚 𝟏𝟖𝐰 𝐰𝐚𝐥𝐚 𝐜𝐡𝐚𝐫𝐠𝐞𝐫 🔥🤩",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    " 𝐭𝐞𝐫𝐢 𝐦𝐮𝐦𝐦𝐲 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐭𝐞𝐫𝐞 𝐥𝐚𝐧𝐝 𝐤𝐨 𝐝𝐚𝐥 𝐤𝐞 𝐤𝐚𝐚𝐭 𝐝𝐮𝐧𝐠𝐚 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝 🔪😂🔥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐡𝐚𝐢𝐫 𝐝𝐫𝐲𝐞𝐫 𝐜𝐡𝐚𝐥𝐚 𝐝𝐮𝐧𝐠𝐚𝐚💥🔥🔥",
    "ꜱ𝐮𝐚𝐫 𝐤𝐞 𝐩𝐢𝐥𝐥𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 ꜱ𝐚𝐝𝐚𝐤 𝐩𝐫 𝐥𝐢𝐭𝐚𝐤𝐞 𝐜𝐡𝐨𝐝 𝐝𝐮𝐧𝐠𝐚 😂😆🤤",
    " 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐁𝐇𝐎𝐒𝐃𝐄 𝐌𝐄 𝐀𝐂 𝐋𝐀𝐆𝐀 𝐃𝐔𝐍𝐆𝐀 𝐒𝐀𝐀𝐑𝐈 𝐆𝐀𝐑𝐌𝐈 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐀𝐘𝐄𝐆𝐈",
    " 𝗧𝗘𝗥𝗜 𝗕𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 𝗨𝗦𝗘𝗥𝗕𝗢𝗧 𝗟𝗔𝗚𝗔𝗔𝗨𝗡𝗚𝗔 𝗦𝗔𝗦𝗧𝗘 𝗦𝗣𝗔𝗠 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘",
    "𝐓𝐄𝐑𝐈 𝐌𝐔𝐌𝐌𝐘 𝐀𝐔𝐑 𝐁𝐀𝐇𝐄𝐍 𝐊𝐎 𝐃𝐀𝐔𝐃𝐀 𝐃𝐀𝐔𝐃𝐀 𝐍𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐔𝐍𝐊𝐄 𝐍𝐎 𝐁𝐎𝐋𝐍𝐄 𝐏𝐄 𝐁𝐇𝐈 𝐋𝐀𝐍𝐃 𝐆𝐇𝐔𝐒𝐀 𝐃𝐔𝐍𝐆𝐀 𝐀𝐍𝐃𝐄𝐑 𝐓𝐀𝐊 😎😎🤣🔥",
    "�𝐞𝐫𝐢 𝐠𝐟 𝐡𝐞 𝐛𝐚𝐝𝐢 ꜱ𝐞𝐱𝐲 𝐮ꜱ𝐤𝐨 𝐩𝐢𝐥𝐚𝐤𝐞 𝐜𝐡𝐨𝐨𝐝𝐞𝐧𝐠𝐞 𝐩𝐞𝐩ꜱ𝐢",
    " 𝐭𝐞𝐫𝐚 𝐩𝐞𝐡𝐥𝐚 𝐛𝐚𝐚𝐩 𝐡𝐮 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝",
    " 𝐓𝐎𝐇𝐀𝐑 𝐁𝐀𝐇𝐈𝐍 𝐂𝐇𝐎𝐃𝐔 𝐁𝐁𝐀𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐖𝐃𝐄 𝐔𝐒𝐌𝐄 𝐌𝐈𝐓𝐓𝐈 𝐃𝐀𝐋 𝐊𝐄 𝐂𝐄𝐌𝐄𝐍𝐓 𝐒𝐄 𝐁𝐇𝐀𝐑 𝐃𝐔 🏠🤢🤩💥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗞𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
    " 𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "⏤ 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "⏤͟  𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    " 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "u@   SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "😍👊💥up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA",
    "uW   TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI",
    "uF   SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "ui   APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    " TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uV   TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "u|   TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "uM   TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋�I   GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣�",
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA�;KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA� MADARXHODDDz TERIUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER�NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF   TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC   TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV   TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "uE   TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "ub   TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "u]   TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "u   TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "ui   TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "ug   TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uZ   SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "uZ   TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "u,   TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    ],
    "abuse_raid": [
       "🤩💥🔥🔥uL   TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    "a𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " k𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔!",
    "𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗕𝗘𝗗 𝗣𝗘𝗛𝗜 𝗠𝗨𝗧𝗛 𝗗𝗜𝗔 💦💦💦💦",
    "𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𓄂𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
"𝗧𝗘𝗥𝗜 𝗥Æ𝗡𝗗𝗜 𝗠𝗔́𝗔̀ 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗕𝗔𝗛𝗘𝗡 𝗞𝗘 𝗟𝗢𝗗𝗘𝗘𝗘𝗘𝗘 🤩🥳😳",
 "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗞𝗛𝗨𝗟𝗘 𝗕𝗔𝗝𝗔𝗥 𝗠𝗘 𝗖𝗛𝗢𝗗 𝗗𝗔𝗟𝗔 🤣🤣💋",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘𝗜 𝗦𝗨𝗗𝗢 𝗟𝗔𝗚𝗔 𝗞𝗘 𝗕𝗜𝗚𝗦𝗣𝗔𝗠 𝗟𝗔𝗚𝗔 𝗞𝗘 9999 𝗙𝗨𝗖𝗞 𝗟𝗔𝗚𝗔𝗔 𝗗𝗨 🤩🥳🔥",
 "𝗕𝗘𝗧𝗘 𝗧𝗨 𝗕𝗔𝗔𝗣 𝗦𝗘 𝗟𝗘𝗚𝗔 𝗣𝗔𝗡𝗚𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗞𝗢 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 𝗞𝗔𝗥𝗞𝗘 𝗡𝗔𝗡𝗚𝗔 💦💋",
 "𝗦𝗛𝗔𝗥𝗔𝗠 𝗔𝗔 𝗚𝗬𝗜 𝗛𝗔𝗜 𝗧𝗢 𝗡𝗔𝗭𝗥𝗘𝗡 𝗝𝗛𝗨𝗞𝗔 𝗟𝗜𝗝𝗜𝗬𝗘 𝗢𝗥 𝗔𝗚𝗔𝗥 𝗟𝗨𝗡𝗗 𝗠𝗘 𝗗𝗔𝗠 𝗡𝗛𝗜 𝗧𝗢 𝗦𝗛𝗜𝗟𝗔𝗝𝗘𝗘𝗧 𝗞𝗛𝗔 𝗟𝗜𝗝𝗜𝗬𝗘...🤣😂😂",
"𓄂𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗦𝗨𝗡 𝗦𝗨𝗡 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗝𝗛𝗔𝗡𝗧𝗢 𝗞𝗘 𝗦𝗢𝗨𝗗𝗔𝗚𝗔𝗥 𝗔𝗣𝗡𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗡𝗨𝗗𝗘𝗦 𝗕𝗛𝗘𝟑 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗢 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗞𝗨𝗧𝗧𝗘 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘 😂👻🔥",
"𝗧𝗘𝗥𝗜 𝗠𝗔𝗨𝗦𝗜 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗜𝗡𝗗𝗜𝗔𝗡 𝗥𝗔𝗜𝗟𝗪𝗔𝗬 🚂💥😂",
"t𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗛𝗢𝗗 𝗞𝗘 𝗨𝗦𝗠𝗘 𝗖𝗬𝗟𝗜𝗡𝗗𝗘𝗥 ⛽️ 𝗙𝗜𝗧 𝗞𝗔𝗥𝗞𝗘 𝗨𝗦𝗠𝗘𝗘 𝗗𝗔𝗟 𝗠𝗔𝗞𝗛𝗔𝗡𝗜 𝗕𝗔𝗡𝗔𝗨𝗡𝗚𝗔𝗔𝗔🤩👊🔥",
"𝗦𝗣𝗘𝗘𝗗 𝗟𝗔𝗔𝗔 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 💋💦🤣",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗔 𝗚𝗥𝗢𝗨𝗣 𝗩𝗔𝗔𝗟𝗢𝗡 𝗦𝗔𝗔𝗧𝗛 𝗠𝗜𝗟𝗞𝗘 𝗚𝗔𝗡𝗚 𝗕𝗔𝗡𝗚 𝗞𝗥𝗨𝗡𝗚𝗔🙌🏻☠️",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗘 𝗦𝗔𝗔𝗧𝗛 𝗟𝗨𝗗𝗢 𝗞𝗛𝗘𝗟𝗧𝗘 𝗞𝗛𝗘𝗟𝗧𝗘 𝗨𝗦𝗞𝗘 𝗠𝗨𝗛 𝗠𝗘 𝗔𝗣𝗡𝗔 𝗟𝗢𝗗𝗔 𝗗𝗘 𝗗𝗨𝗡𝗚𝗔☝🏻☝🏻😬",
"𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗚𝗜𝗧𝗛𝗨𝗕 𝗗𝗔𝗟 𝗞𝗘 𝗔𝗣𝗡𝗔 𝗕𝗢𝗧 𝗛𝗢𝗦𝗧 𝗞𝗔𝗥𝗨𝗡𝗚𝗔𝗔 🤩👊👤😍",
"𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗘𝗥𝗔 𝗟𝗨𝗡𝗗 𝗞𝗔𝗔𝗟𝗔",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 ", 
"𝐭𝐞𝐫𝐢 𝐯𝐚𝐡𝐞𝐞𝐧 𝐤𝐨 𝐚𝐩𝐧𝐞 𝐥𝐮𝐧𝐝 𝐩𝐫 𝐢𝐭𝐧𝐚 𝐣𝐡𝐮𝐥𝐚𝐚𝐮𝐧𝐠𝐚 𝐤𝐢 𝐣𝐡𝐮𝐥𝐭𝐞 𝐣𝐡𝐮𝐥𝐭𝐞 𝐡𝐢 𝐛𝐚𝐜𝐡𝐚 𝐩𝐚𝐢𝐝𝐚 𝐤𝐫 𝐝𝐞𝐠𝐢 💦💋",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞 ꜱ𝐜𝐨𝐨𝐭𝐞𝐫 𝐝𝐚𝐚𝐥 𝐝𝐮𝐠𝐚👅",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐚 𝐛𝐞𝐝 𝐩𝐞𝐡𝐢 𝐦𝐮𝐭𝐡 𝐝𝐢𝐚 💦💦💦💦",
    " 𝐚𝐫𝐞 𝐫𝐞 𝐦𝐞𝐫𝐞 𝐛𝐞𝐭𝐞 𝐤𝐲𝐨𝐮𝐧 ꜱ𝐩𝐞𝐞𝐝 𝐩𝐚𝐤𝐚𝐝 𝐧𝐚 𝐩𝐚𝐚𝐚 𝐫𝐚𝐡𝐚 𝐚𝐩𝐧𝐞 𝐛𝐚𝐚𝐩 𝐤𝐚 𝐡𝐚𝐡𝐚𝐡🤣🤣",
    " MALUM NA PHR KESE LETA HU M TERI MA KI CHUT TAPA TAPPPPP",
    " 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐚 𝐢𝐭𝐧𝐚 𝐜𝐡𝐨𝐝𝐮𝐧𝐠𝐚 𝐤𝐢 𝐭𝐮 𝐜𝐚𝐡 𝐤𝐞 𝐛𝐡𝐢 𝐰𝐨 𝐦𝐚ꜱ𝐭 𝐜𝐡𝐮𝐝𝐚𝐢 ꜱ𝐞 𝐝𝐮𝐫 𝐧𝐡𝐢 𝐣𝐚 𝐩𝐚𝐲𝐞𝐠𝐚𝐚 😏😏🤩😍",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐠𝐢𝐭𝐡𝐮𝐛 𝐝𝐚𝐥 𝐤𝐞 𝐚𝐩𝐧𝐚 𝐛𝐨𝐭 𝐡𝐨ꜱ𝐭 𝐤𝐚𝐫𝐮𝐧𝐠𝐚𝐚 🤩👊👤😍",
    " 𝐭𝐞𝐫𝐢 𝐛𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐮𝐭 𝐤𝐚𝐚𝐥𝐢🙁🤣💥",
    "𝐠𝐚𝐥𝐢 𝐠𝐚𝐥𝐢 𝐦𝐞 𝐫𝐞𝐡𝐭𝐚 𝐡𝐞 ꜱ𝐚𝐧𝐝 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝 𝐝𝐚𝐥𝐚 𝐨𝐫 𝐛𝐚𝐧𝐚 𝐝𝐢𝐚 𝐫𝐚𝐧𝐝 🤤🤣",
    " 𝐫𝐚𝐧𝐝𝐢𝐤𝐞 𝐛𝐚𝐜𝐡𝐡𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝𝐮 𝐜𝐡𝐚𝐥 𝐧𝐢𝐤𝐚𝐥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐚𝐩𝐩𝐥𝐞 𝐤𝐚 𝟏𝟖𝐰 𝐰𝐚𝐥𝐚 𝐜𝐡𝐚𝐫𝐠𝐞𝐫 🔥🤩",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    " 𝐭𝐞𝐫𝐢 𝐦𝐮𝐦𝐦𝐲 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐭𝐞𝐫𝐞 𝐥𝐚𝐧𝐝 𝐤𝐨 𝐝𝐚𝐥 𝐤𝐞 𝐤𝐚𝐚𝐭 𝐝𝐮𝐧𝐠𝐚 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝 🔪😂🔥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐡𝐚𝐢𝐫 𝐝𝐫𝐲𝐞𝐫 𝐜𝐡𝐚𝐥𝐚 𝐝𝐮𝐧𝐠𝐚𝐚💥🔥🔥",
    "ꜱ𝐮𝐚𝐫 𝐤𝐞 𝐩𝐢𝐥𝐥𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 ꜱ𝐚𝐝𝐚𝐤 𝐩𝐫 𝐥𝐢𝐭𝐚𝐤𝐞 𝐜𝐡𝐨𝐝 𝐝𝐮𝐧𝐠𝐚 😂😆🤤",
    " 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐁𝐇𝐎𝐒𝐃𝐄 𝐌𝐄 𝐀𝐂 𝐋𝐀𝐆𝐀 𝐃𝐔𝐍𝐆𝐀 𝐒𝐀𝐀𝐑𝐈 𝐆𝐀𝐑𝐌𝐈 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐀𝐘𝐄𝐆𝐈",
    " 𝗧𝗘𝗥𝗜 𝗕𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 𝗨𝗦𝗘𝗥𝗕𝗢𝗧 𝗟𝗔𝗚𝗔𝗔𝗨𝗡𝗚𝗔 𝗦𝗔𝗦𝗧𝗘 𝗦𝗣𝗔𝗠 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘",
    "𝐓𝐄𝐑𝐈 𝐌𝐔𝐌𝐌𝐘 𝐀𝐔𝐑 𝐁𝐀𝐇𝐄𝐍 𝐊𝐎 𝐃𝐀𝐔𝐃𝐀 𝐃𝐀𝐔𝐃𝐀 𝐍𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐔𝐍𝐊𝐄 𝐍𝐎 𝐁𝐎𝐋𝐍𝐄 𝐏𝐄 𝐁𝐇𝐈 𝐋𝐀𝐍𝐃 𝐆𝐇𝐔𝐒𝐀 𝐃𝐔𝐍𝐆𝐀 𝐀𝐍𝐃𝐄𝐑 𝐓𝐀𝐊 😎😎🤣🔥",
    "�𝐞𝐫𝐢 𝐠𝐟 𝐡𝐞 𝐛𝐚𝐝𝐢 ꜱ𝐞𝐱𝐲 𝐮ꜱ𝐤𝐨 𝐩𝐢𝐥𝐚𝐤𝐞 𝐜𝐡𝐨𝐨𝐝𝐞𝐧𝐠𝐞 𝐩𝐞𝐩ꜱ𝐢",
    " 𝐭𝐞𝐫𝐚 𝐩𝐞𝐡𝐥𝐚 𝐛𝐚𝐚𝐩 𝐡𝐮 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝",
    " 𝐓𝐎𝐇𝐀𝐑 𝐁𝐀𝐇𝐈𝐍 𝐂𝐇𝐎𝐃𝐔 𝐁𝐁𝐀𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐖𝐃𝐄 𝐔𝐒𝐌𝐄 𝐌𝐈𝐓𝐓𝐈 𝐃𝐀𝐋 𝐊𝐄 𝐂𝐄𝐌𝐄𝐍𝐓 𝐒𝐄 𝐁𝐇𝐀𝐑 𝐃𝐔 🏠🤢🤩💥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗞𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
    " 𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "⏤ 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "⏤͟  𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    " 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "u@   SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "😍👊💥up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA",
    "uW   TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI",
    "uF   SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "ui   APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    " TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uV   TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "u|   TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "uM   TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋�I   GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣�",
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA�;KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA� MADARXHODDDz TERIUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER�NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF   TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC   TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV   TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "uE   TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "ub   TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "u]   TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "u   TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "ui   TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "ug   TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uZ   SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "uZ   TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "u,   TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    ],
    "flirt_lines": [
        "🤩💥🔥🔥uL   TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    "a𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " k𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔!",
    "𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗕𝗘𝗗 𝗣𝗘𝗛𝗜 𝗠𝗨𝗧𝗛 𝗗𝗜𝗔 💦💦💦💦",
    "𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𓄂𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
"𝗧𝗘𝗥𝗜 𝗥Æ𝗡𝗗𝗜 𝗠𝗔́𝗔̀ 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗕𝗔𝗛𝗘𝗡 𝗞𝗘 𝗟𝗢𝗗𝗘𝗘𝗘𝗘𝗘 🤩🥳😳",
 "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗞𝗛𝗨𝗟𝗘 𝗕𝗔𝗝𝗔𝗥 𝗠𝗘 𝗖𝗛𝗢𝗗 𝗗𝗔𝗟𝗔 🤣🤣💋",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘𝗜 𝗦𝗨𝗗𝗢 𝗟𝗔𝗚𝗔 𝗞𝗘 𝗕𝗜𝗚𝗦𝗣𝗔𝗠 𝗟𝗔𝗚𝗔 𝗞𝗘 9999 𝗙𝗨𝗖𝗞 𝗟𝗔𝗚𝗔𝗔 𝗗𝗨 🤩🥳🔥",
 "𝗕𝗘𝗧𝗘 𝗧𝗨 𝗕𝗔𝗔𝗣 𝗦𝗘 𝗟𝗘𝗚𝗔 𝗣𝗔𝗡𝗚𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗞𝗢 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 𝗞𝗔𝗥𝗞𝗘 𝗡𝗔𝗡𝗚𝗔 💦💋",
 "𝗦𝗛𝗔𝗥𝗔𝗠 𝗔𝗔 𝗚𝗬𝗜 𝗛𝗔𝗜 𝗧𝗢 𝗡𝗔𝗭𝗥𝗘𝗡 𝗝𝗛𝗨𝗞𝗔 𝗟𝗜𝗝𝗜𝗬𝗘 𝗢𝗥 𝗔𝗚𝗔𝗥 𝗟𝗨𝗡𝗗 𝗠𝗘 𝗗𝗔𝗠 𝗡𝗛𝗜 𝗧𝗢 𝗦𝗛𝗜𝗟𝗔𝗝𝗘𝗘𝗧 𝗞𝗛𝗔 𝗟𝗜𝗝𝗜𝗬𝗘...🤣😂😂",
"𓄂𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗦𝗨𝗡 𝗦𝗨𝗡 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗝𝗛𝗔𝗡𝗧𝗢 𝗞𝗘 𝗦𝗢𝗨𝗗𝗔𝗚𝗔𝗥 𝗔𝗣𝗡𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗡𝗨𝗗𝗘𝗦 𝗕𝗛𝗘𝟑 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗢 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗞𝗨𝗧𝗧𝗘 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘 😂👻🔥",
"𝗧𝗘𝗥𝗜 𝗠𝗔𝗨𝗦𝗜 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗜𝗡𝗗𝗜𝗔𝗡 𝗥𝗔𝗜𝗟𝗪𝗔𝗬 🚂💥😂",
"t𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗛𝗢𝗗 𝗞𝗘 𝗨𝗦𝗠𝗘 𝗖𝗬𝗟𝗜𝗡𝗗𝗘𝗥 ⛽️ 𝗙𝗜𝗧 𝗞𝗔𝗥𝗞𝗘 𝗨𝗦𝗠𝗘𝗘 𝗗𝗔𝗟 𝗠𝗔𝗞𝗛𝗔𝗡𝗜 𝗕𝗔𝗡𝗔𝗨𝗡𝗚𝗔𝗔𝗔🤩👊🔥",
"𝗦𝗣𝗘𝗘𝗗 𝗟𝗔𝗔𝗔 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 💋💦🤣",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗔 𝗚𝗥𝗢𝗨𝗣 𝗩𝗔𝗔𝗟𝗢𝗡 𝗦𝗔𝗔𝗧𝗛 𝗠𝗜𝗟𝗞𝗘 𝗚𝗔𝗡𝗚 𝗕𝗔𝗡𝗚 𝗞𝗥𝗨𝗡𝗚𝗔🙌🏻☠️",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗘 𝗦𝗔𝗔𝗧𝗛 𝗟𝗨𝗗𝗢 𝗞𝗛𝗘𝗟𝗧𝗘 𝗞𝗛𝗘𝗟𝗧𝗘 𝗨𝗦𝗞𝗘 𝗠𝗨𝗛 𝗠𝗘 𝗔𝗣𝗡𝗔 𝗟𝗢𝗗𝗔 𝗗𝗘 𝗗𝗨𝗡𝗚𝗔☝🏻☝🏻😬",
"𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗚𝗜𝗧𝗛𝗨𝗕 𝗗𝗔𝗟 𝗞𝗘 𝗔𝗣𝗡𝗔 𝗕𝗢𝗧 𝗛𝗢𝗦𝗧 𝗞𝗔𝗥𝗨𝗡𝗚𝗔𝗔 🤩👊👤😍",
"𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗘𝗥𝗔 𝗟𝗨𝗡𝗗 𝗞𝗔𝗔𝗟𝗔",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 ", 
"𝐭𝐞𝐫𝐢 𝐯𝐚𝐡𝐞𝐞𝐧 𝐤𝐨 𝐚𝐩𝐧𝐞 𝐥𝐮𝐧𝐝 𝐩𝐫 𝐢𝐭𝐧𝐚 𝐣𝐡𝐮𝐥𝐚𝐚𝐮𝐧𝐠𝐚 𝐤𝐢 𝐣𝐡𝐮𝐥𝐭𝐞 𝐣𝐡𝐮𝐥𝐭𝐞 𝐡𝐢 𝐛𝐚𝐜𝐡𝐚 𝐩𝐚𝐢𝐝𝐚 𝐤𝐫 𝐝𝐞𝐠𝐢 💦💋",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞 ꜱ𝐜𝐨𝐨𝐭𝐞𝐫 𝐝𝐚𝐚𝐥 𝐝𝐮𝐠𝐚👅",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐚 𝐛𝐞𝐝 𝐩𝐞𝐡𝐢 𝐦𝐮𝐭𝐡 𝐝𝐢𝐚 💦💦💦💦",
    " 𝐚𝐫𝐞 𝐫𝐞 𝐦𝐞𝐫𝐞 𝐛𝐞𝐭𝐞 𝐤𝐲𝐨𝐮𝐧 ꜱ𝐩𝐞𝐞𝐝 𝐩𝐚𝐤𝐚𝐝 𝐧𝐚 𝐩𝐚𝐚𝐚 𝐫𝐚𝐡𝐚 𝐚𝐩𝐧𝐞 𝐛𝐚𝐚𝐩 𝐤𝐚 𝐡𝐚𝐡𝐚𝐡🤣🤣",
    " MALUM NA PHR KESE LETA HU M TERI MA KI CHUT TAPA TAPPPPP",
    " 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐚 𝐢𝐭𝐧𝐚 𝐜𝐡𝐨𝐝𝐮𝐧𝐠𝐚 𝐤𝐢 𝐭𝐮 𝐜𝐚𝐡 𝐤𝐞 𝐛𝐡𝐢 𝐰𝐨 𝐦𝐚ꜱ𝐭 𝐜𝐡𝐮𝐝𝐚𝐢 ꜱ𝐞 𝐝𝐮𝐫 𝐧𝐡𝐢 𝐣𝐚 𝐩𝐚𝐲𝐞𝐠𝐚𝐚 😏😏🤩😍",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐠𝐢𝐭𝐡𝐮𝐛 𝐝𝐚𝐥 𝐤𝐞 𝐚𝐩𝐧𝐚 𝐛𝐨𝐭 𝐡𝐨ꜱ𝐭 𝐤𝐚𝐫𝐮𝐧𝐠𝐚𝐚 🤩👊👤😍",
    " 𝐭𝐞𝐫𝐢 𝐛𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐮𝐭 𝐤𝐚𝐚𝐥𝐢🙁🤣💥",
    "𝐠𝐚𝐥𝐢 𝐠𝐚𝐥𝐢 𝐦𝐞 𝐫𝐞𝐡𝐭𝐚 𝐡𝐞 ꜱ𝐚𝐧𝐝 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝 𝐝𝐚𝐥𝐚 𝐨𝐫 𝐛𝐚𝐧𝐚 𝐝𝐢𝐚 𝐫𝐚𝐧𝐝 🤤🤣",
    " 𝐫𝐚𝐧𝐝𝐢𝐤𝐞 𝐛𝐚𝐜𝐡𝐡𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝𝐮 𝐜𝐡𝐚𝐥 𝐧𝐢𝐤𝐚𝐥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐚𝐩𝐩𝐥𝐞 𝐤𝐚 𝟏𝟖𝐰 𝐰𝐚𝐥𝐚 𝐜𝐡𝐚𝐫𝐠𝐞𝐫 🔥🤩",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    " 𝐭𝐞𝐫𝐢 𝐦𝐮𝐦𝐦𝐲 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐭𝐞𝐫𝐞 𝐥𝐚𝐧𝐝 𝐤𝐨 𝐝𝐚𝐥 𝐤𝐞 𝐤𝐚𝐚𝐭 𝐝𝐮𝐧𝐠𝐚 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝 🔪😂🔥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐡𝐚𝐢𝐫 𝐝𝐫𝐲𝐞𝐫 𝐜𝐡𝐚𝐥𝐚 𝐝𝐮𝐧𝐠𝐚𝐚💥🔥🔥",
    "ꜱ𝐮𝐚𝐫 𝐤𝐞 𝐩𝐢𝐥𝐥𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 ꜱ𝐚𝐝𝐚𝐤 𝐩𝐫 𝐥𝐢𝐭𝐚𝐤𝐞 𝐜𝐡𝐨𝐝 𝐝𝐮𝐧𝐠𝐚 😂😆🤤",
    " 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐁𝐇𝐎𝐒𝐃𝐄 𝐌𝐄 𝐀𝐂 𝐋𝐀𝐆𝐀 𝐃𝐔𝐍𝐆𝐀 𝐒𝐀𝐀𝐑𝐈 𝐆𝐀𝐑𝐌𝐈 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐀𝐘𝐄𝐆𝐈",
    " 𝗧𝗘𝗥𝗜 𝗕𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 𝗨𝗦𝗘𝗥𝗕𝗢𝗧 𝗟𝗔𝗚𝗔𝗔𝗨𝗡𝗚𝗔 𝗦𝗔𝗦𝗧𝗘 𝗦𝗣𝗔𝗠 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘",
    "𝐓𝐄𝐑𝐈 𝐌𝐔𝐌𝐌𝐘 𝐀𝐔𝐑 𝐁𝐀𝐇𝐄𝐍 𝐊𝐎 𝐃𝐀𝐔𝐃𝐀 𝐃𝐀𝐔𝐃𝐀 𝐍𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐔𝐍𝐊𝐄 𝐍𝐎 𝐁𝐎𝐋𝐍𝐄 𝐏𝐄 𝐁𝐇𝐈 𝐋𝐀𝐍𝐃 𝐆𝐇𝐔𝐒𝐀 𝐃𝐔𝐍𝐆𝐀 𝐀𝐍𝐃𝐄𝐑 𝐓𝐀𝐊 😎😎🤣🔥",
    "�𝐞𝐫𝐢 𝐠𝐟 𝐡𝐞 𝐛𝐚𝐝𝐢 ꜱ𝐞𝐱𝐲 𝐮ꜱ𝐤𝐨 𝐩𝐢𝐥𝐚𝐤𝐞 𝐜𝐡𝐨𝐨𝐝𝐞𝐧𝐠𝐞 𝐩𝐞𝐩ꜱ𝐢",
    " 𝐭𝐞𝐫𝐚 𝐩𝐞𝐡𝐥𝐚 𝐛𝐚𝐚𝐩 𝐡𝐮 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝",
    " 𝐓𝐎𝐇𝐀𝐑 𝐁𝐀𝐇𝐈𝐍 𝐂𝐇𝐎𝐃𝐔 𝐁𝐁𝐀𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐖𝐃𝐄 𝐔𝐒𝐌𝐄 𝐌𝐈𝐓𝐓𝐈 𝐃𝐀𝐋 𝐊𝐄 𝐂𝐄𝐌𝐄𝐍𝐓 𝐒𝐄 𝐁𝐇𝐀𝐑 𝐃𝐔 🏠🤢🤩💥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗞𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
    " 𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "⏤ 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "⏤͟  𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    " 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "u@   SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "😍👊💥up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA",
    "uW   TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI",
    "uF   SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "ui   APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    " TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uV   TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "u|   TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "uM   TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋�I   GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣�",
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA�;KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA� MADARXHODDDz TERIUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER�NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF   TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC   TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV   TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "uE   TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "ub   TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "u]   TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "u   TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "ui   TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "ug   TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uZ   SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "uZ   TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "u,   TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    ],
    "reply_raid": [
       "🤩💥🔥🔥uL   TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    "a𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " k𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔!",
    "𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗕𝗘𝗗 𝗣𝗘𝗛𝗜 𝗠𝗨𝗧𝗛 𝗗𝗜𝗔 💦💦💦💦",
    "𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𓄂𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
"𝗧𝗘𝗥𝗜 𝗥Æ𝗡𝗗𝗜 𝗠𝗔́𝗔̀ 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗕𝗔𝗛𝗘𝗡 𝗞𝗘 𝗟𝗢𝗗𝗘𝗘𝗘𝗘𝗘 🤩🥳😳",
 "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗞𝗛𝗨𝗟𝗘 𝗕𝗔𝗝𝗔𝗥 𝗠𝗘 𝗖𝗛𝗢𝗗 𝗗𝗔𝗟𝗔 🤣🤣💋",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘𝗜 𝗦𝗨𝗗𝗢 𝗟𝗔𝗚𝗔 𝗞𝗘 𝗕𝗜𝗚𝗦𝗣𝗔𝗠 𝗟𝗔𝗚𝗔 𝗞𝗘 9999 𝗙𝗨𝗖𝗞 𝗟𝗔𝗚𝗔𝗔 𝗗𝗨 🤩🥳🔥",
 "𝗕𝗘𝗧𝗘 𝗧𝗨 𝗕𝗔𝗔𝗣 𝗦𝗘 𝗟𝗘𝗚𝗔 𝗣𝗔𝗡𝗚𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗞𝗢 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 𝗞𝗔𝗥𝗞𝗘 𝗡𝗔𝗡𝗚𝗔 💦💋",
 "𝗦𝗛𝗔𝗥𝗔𝗠 𝗔𝗔 𝗚𝗬𝗜 𝗛𝗔𝗜 𝗧𝗢 𝗡𝗔𝗭𝗥𝗘𝗡 𝗝𝗛𝗨𝗞𝗔 𝗟𝗜𝗝𝗜𝗬𝗘 𝗢𝗥 𝗔𝗚𝗔𝗥 𝗟𝗨𝗡𝗗 𝗠𝗘 𝗗𝗔𝗠 𝗡𝗛𝗜 𝗧𝗢 𝗦𝗛𝗜𝗟𝗔𝗝𝗘𝗘𝗧 𝗞𝗛𝗔 𝗟𝗜𝗝𝗜𝗬𝗘...🤣😂😂",
"𓄂𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗦𝗨𝗡 𝗦𝗨𝗡 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗝𝗛𝗔𝗡𝗧𝗢 𝗞𝗘 𝗦𝗢𝗨𝗗𝗔𝗚𝗔𝗥 𝗔𝗣𝗡𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗡𝗨𝗗𝗘𝗦 𝗕𝗛𝗘𝟑 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗢 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗞𝗨𝗧𝗧𝗘 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘 😂👻🔥",
"𝗧𝗘𝗥𝗜 𝗠𝗔𝗨𝗦𝗜 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗜𝗡𝗗𝗜𝗔𝗡 𝗥𝗔𝗜𝗟𝗪𝗔𝗬 🚂💥😂",
"t𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗛𝗢𝗗 𝗞𝗘 𝗨𝗦𝗠𝗘 𝗖𝗬𝗟𝗜𝗡𝗗𝗘𝗥 ⛽️ 𝗙𝗜𝗧 𝗞𝗔𝗥𝗞𝗘 𝗨𝗦𝗠𝗘𝗘 𝗗𝗔𝗟 𝗠𝗔𝗞𝗛𝗔𝗡𝗜 𝗕𝗔𝗡𝗔𝗨𝗡𝗚𝗔𝗔𝗔🤩👊🔥",
"𝗦𝗣𝗘𝗘𝗗 𝗟𝗔𝗔𝗔 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 💋💦🤣",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗔 𝗚𝗥𝗢𝗨𝗣 𝗩𝗔𝗔𝗟𝗢𝗡 𝗦𝗔𝗔𝗧𝗛 𝗠𝗜𝗟𝗞𝗘 𝗚𝗔𝗡𝗚 𝗕𝗔𝗡𝗚 𝗞𝗥𝗨𝗡𝗚𝗔🙌🏻☠️",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗘 𝗦𝗔𝗔𝗧𝗛 𝗟𝗨𝗗𝗢 𝗞𝗛𝗘𝗟𝗧𝗘 𝗞𝗛𝗘𝗟𝗧𝗘 𝗨𝗦𝗞𝗘 𝗠𝗨𝗛 𝗠𝗘 𝗔𝗣𝗡𝗔 𝗟𝗢𝗗𝗔 𝗗𝗘 𝗗𝗨𝗡𝗚𝗔☝🏻☝🏻😬",
"𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗚𝗜𝗧𝗛𝗨𝗕 𝗗𝗔𝗟 𝗞𝗘 𝗔𝗣𝗡𝗔 𝗕𝗢𝗧 𝗛𝗢𝗦𝗧 𝗞𝗔𝗥𝗨𝗡𝗚𝗔𝗔 🤩👊👤😍",
"𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗘𝗥𝗔 𝗟𝗨𝗡𝗗 𝗞𝗔𝗔𝗟𝗔",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 ", 
"𝐭𝐞𝐫𝐢 𝐯𝐚𝐡𝐞𝐞𝐧 𝐤𝐨 𝐚𝐩𝐧𝐞 𝐥𝐮𝐧𝐝 𝐩𝐫 𝐢𝐭𝐧𝐚 𝐣𝐡𝐮𝐥𝐚𝐚𝐮𝐧𝐠𝐚 𝐤𝐢 𝐣𝐡𝐮𝐥𝐭𝐞 𝐣𝐡𝐮𝐥𝐭𝐞 𝐡𝐢 𝐛𝐚𝐜𝐡𝐚 𝐩𝐚𝐢𝐝𝐚 𝐤𝐫 𝐝𝐞𝐠𝐢 💦💋",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞 ꜱ𝐜𝐨𝐨𝐭𝐞𝐫 𝐝𝐚𝐚𝐥 𝐝𝐮𝐠𝐚👅",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐚 𝐛𝐞𝐝 𝐩𝐞𝐡𝐢 𝐦𝐮𝐭𝐡 𝐝𝐢𝐚 💦💦💦💦",
    " 𝐚𝐫𝐞 𝐫𝐞 𝐦𝐞𝐫𝐞 𝐛𝐞𝐭𝐞 𝐤𝐲𝐨𝐮𝐧 ꜱ𝐩𝐞𝐞𝐝 𝐩𝐚𝐤𝐚𝐝 𝐧𝐚 𝐩𝐚𝐚𝐚 𝐫𝐚𝐡𝐚 𝐚𝐩𝐧𝐞 𝐛𝐚𝐚𝐩 𝐤𝐚 𝐡𝐚𝐡𝐚𝐡🤣🤣",
    " MALUM NA PHR KESE LETA HU M TERI MA KI CHUT TAPA TAPPPPP",
    " 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐚 𝐢𝐭𝐧𝐚 𝐜𝐡𝐨𝐝𝐮𝐧𝐠𝐚 𝐤𝐢 𝐭𝐮 𝐜𝐚𝐡 𝐤𝐞 𝐛𝐡𝐢 𝐰𝐨 𝐦𝐚ꜱ𝐭 𝐜𝐡𝐮𝐝𝐚𝐢 ꜱ𝐞 𝐝𝐮𝐫 𝐧𝐡𝐢 𝐣𝐚 𝐩𝐚𝐲𝐞𝐠𝐚𝐚 😏😏🤩😍",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐠𝐢𝐭𝐡𝐮𝐛 𝐝𝐚𝐥 𝐤𝐞 𝐚𝐩𝐧𝐚 𝐛𝐨𝐭 𝐡𝐨ꜱ𝐭 𝐤𝐚𝐫𝐮𝐧𝐠𝐚𝐚 🤩👊👤😍",
    " 𝐭𝐞𝐫𝐢 𝐛𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐮𝐭 𝐤𝐚𝐚𝐥𝐢🙁🤣💥",
    "𝐠𝐚𝐥𝐢 𝐠𝐚𝐥𝐢 𝐦𝐞 𝐫𝐞𝐡𝐭𝐚 𝐡𝐞 ꜱ𝐚𝐧𝐝 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝 𝐝𝐚𝐥𝐚 𝐨𝐫 𝐛𝐚𝐧𝐚 𝐝𝐢𝐚 𝐫𝐚𝐧𝐝 🤤🤣",
    " 𝐫𝐚𝐧𝐝𝐢𝐤𝐞 𝐛𝐚𝐜𝐡𝐡𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝𝐮 𝐜𝐡𝐚𝐥 𝐧𝐢𝐤𝐚𝐥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐚𝐩𝐩𝐥𝐞 𝐤𝐚 𝟏𝟖𝐰 𝐰𝐚𝐥𝐚 𝐜𝐡𝐚𝐫𝐠𝐞𝐫 🔥🤩",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    " 𝐭𝐞𝐫𝐢 𝐦𝐮𝐦𝐦𝐲 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐭𝐞𝐫𝐞 𝐥𝐚𝐧𝐝 𝐤𝐨 𝐝𝐚𝐥 𝐤𝐞 𝐤𝐚𝐚𝐭 𝐝𝐮𝐧𝐠𝐚 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝 🔪😂🔥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐡𝐚𝐢𝐫 𝐝𝐫𝐲𝐞𝐫 𝐜𝐡𝐚𝐥𝐚 𝐝𝐮𝐧𝐠𝐚𝐚💥🔥🔥",
    "ꜱ𝐮𝐚𝐫 𝐤𝐞 𝐩𝐢𝐥𝐥𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 ꜱ𝐚𝐝𝐚𝐤 𝐩𝐫 𝐥𝐢𝐭𝐚𝐤𝐞 𝐜𝐡𝐨𝐝 𝐝𝐮𝐧𝐠𝐚 😂😆🤤",
    " 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐁𝐇𝐎𝐒𝐃𝐄 𝐌𝐄 𝐀𝐂 𝐋𝐀𝐆𝐀 𝐃𝐔𝐍𝐆𝐀 𝐒𝐀𝐀𝐑𝐈 𝐆𝐀𝐑𝐌𝐈 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐀𝐘𝐄𝐆𝐈",
    " 𝗧𝗘𝗥𝗜 𝗕𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 𝗨𝗦𝗘𝗥𝗕𝗢𝗧 𝗟𝗔𝗚𝗔𝗔𝗨𝗡𝗚𝗔 𝗦𝗔𝗦𝗧𝗘 𝗦𝗣𝗔𝗠 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘",
    "𝐓𝐄𝐑𝐈 𝐌𝐔𝐌𝐌𝐘 𝐀𝐔𝐑 𝐁𝐀𝐇𝐄𝐍 𝐊𝐎 𝐃𝐀𝐔𝐃𝐀 𝐃𝐀𝐔𝐃𝐀 𝐍𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐔𝐍𝐊𝐄 𝐍𝐎 𝐁𝐎𝐋𝐍𝐄 𝐏𝐄 𝐁𝐇𝐈 𝐋𝐀𝐍𝐃 𝐆𝐇𝐔𝐒𝐀 𝐃𝐔𝐍𝐆𝐀 𝐀𝐍𝐃𝐄𝐑 𝐓𝐀𝐊 😎😎🤣🔥",
    "�𝐞𝐫𝐢 𝐠𝐟 𝐡𝐞 𝐛𝐚𝐝𝐢 ꜱ𝐞𝐱𝐲 𝐮ꜱ𝐤𝐨 𝐩𝐢𝐥𝐚𝐤𝐞 𝐜𝐡𝐨𝐨𝐝𝐞𝐧𝐠𝐞 𝐩𝐞𝐩ꜱ𝐢",
    " 𝐭𝐞𝐫𝐚 𝐩𝐞𝐡𝐥𝐚 𝐛𝐚𝐚𝐩 𝐡𝐮 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝",
    " 𝐓𝐎𝐇𝐀𝐑 𝐁𝐀𝐇𝐈𝐍 𝐂𝐇𝐎𝐃𝐔 𝐁𝐁𝐀𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐖𝐃𝐄 𝐔𝐒𝐌𝐄 𝐌𝐈𝐓𝐓𝐈 𝐃𝐀𝐋 𝐊𝐄 𝐂𝐄𝐌𝐄𝐍𝐓 𝐒𝐄 𝐁𝐇𝐀𝐑 𝐃𝐔 🏠🤢🤩💥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗞𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
    " 𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "⏤ 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "⏤͟  𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    " 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "u@   SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "😍👊💥up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA",
    "uW   TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI",
    "uF   SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "ui   APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    " TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uV   TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "u|   TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "uM   TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋�I   GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣�",
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA�;KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA� MADARXHODDDz TERIUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER�NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF   TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC   TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV   TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "uE   TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "ub   TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "u]   TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "u   TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "ui   TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "ug   TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uZ   SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "uZ   TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "u,   TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    ],
    "flirt_reply": [
       "🤩💥🔥🔥uL   TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    "a𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " k𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔!",
    "𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗔𝗜𝗦𝗘 𝗖𝗛𝗢𝗗𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗕𝗘𝗗 𝗣𝗘𝗛𝗜 𝗠𝗨𝗧𝗛 𝗗𝗜𝗔 💦💦💦💦",
    "𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𓄂𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
"𝗧𝗘𝗥𝗜 𝗥Æ𝗡𝗗𝗜 𝗠𝗔́𝗔̀ 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗕𝗔𝗔𝗣 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗕𝗔𝗛𝗘𝗡 𝗞𝗘 𝗟𝗢𝗗𝗘𝗘𝗘𝗘𝗘 🤩🥳😳",
 "𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗞𝗛𝗨𝗟𝗘 𝗕𝗔𝗝𝗔𝗥 𝗠𝗘 𝗖𝗛𝗢𝗗 𝗗𝗔𝗟𝗔 🤣🤣💋",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘𝗜 𝗦𝗨𝗗𝗢 𝗟𝗔𝗚𝗔 𝗞𝗘 𝗕𝗜𝗚𝗦𝗣𝗔𝗠 𝗟𝗔𝗚𝗔 𝗞𝗘 9999 𝗙𝗨𝗖𝗞 𝗟𝗔𝗚𝗔𝗔 𝗗𝗨 🤩🥳🔥",
 "𝗕𝗘𝗧𝗘 𝗧𝗨 𝗕𝗔𝗔𝗣 𝗦𝗘 𝗟𝗘𝗚𝗔 𝗣𝗔𝗡𝗚𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗔 𝗞𝗢 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 𝗞𝗔𝗥𝗞𝗘 𝗡𝗔𝗡𝗚𝗔 💦💋",
 "𝗦𝗛𝗔𝗥𝗔𝗠 𝗔𝗔 𝗚𝗬𝗜 𝗛𝗔𝗜 𝗧𝗢 𝗡𝗔𝗭𝗥𝗘𝗡 𝗝𝗛𝗨𝗞𝗔 𝗟𝗜𝗝𝗜𝗬𝗘 𝗢𝗥 𝗔𝗚𝗔𝗥 𝗟𝗨𝗡𝗗 𝗠𝗘 𝗗𝗔𝗠 𝗡𝗛𝗜 𝗧𝗢 𝗦𝗛𝗜𝗟𝗔𝗝𝗘𝗘𝗧 𝗞𝗛𝗔 𝗟𝗜𝗝𝗜𝗬𝗘...🤣😂😂",
"𓄂𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗦𝗨𝗡 𝗦𝗨𝗡 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗝𝗛𝗔𝗡𝗧𝗢 𝗞𝗘 𝗦𝗢𝗨𝗗𝗔𝗚𝗔𝗥 𝗔𝗣𝗡𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗡𝗨𝗗𝗘𝗦 𝗕𝗛𝗘𝟑 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗢 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗞𝗨𝗧𝗧𝗘 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘 😂👻🔥",
"𝗧𝗘𝗥𝗜 𝗠𝗔𝗨𝗦𝗜 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗜𝗡𝗗𝗜𝗔𝗡 𝗥𝗔𝗜𝗟𝗪𝗔𝗬 🚂💥😂",
"t𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗛𝗢𝗗 𝗞𝗘 𝗨𝗦𝗠𝗘 𝗖𝗬𝗟𝗜𝗡𝗗𝗘𝗥 ⛽️ 𝗙𝗜𝗧 𝗞𝗔𝗥𝗞𝗘 𝗨𝗦𝗠𝗘𝗘 𝗗𝗔𝗟 𝗠𝗔𝗞𝗛𝗔𝗡𝗜 𝗕𝗔𝗡𝗔𝗨𝗡𝗚𝗔𝗔𝗔🤩👊🔥",
"𝗦𝗣𝗘𝗘𝗗 𝗟𝗔𝗔𝗔 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗖𝗛𝗢𝗗𝗨 𝗥Æ𝗡𝗗𝗜𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 💋💦🤣",
"𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗔 𝗚𝗥𝗢𝗨𝗣 𝗩𝗔𝗔𝗟𝗢𝗡 𝗦𝗔𝗔𝗧𝗛 𝗠𝗜𝗟𝗞𝗘 𝗚𝗔𝗡𝗚 𝗕𝗔𝗡𝗚 𝗞𝗥𝗨𝗡𝗚𝗔🙌🏻☠️",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗘 𝗦𝗔𝗔𝗧𝗛 𝗟𝗨𝗗𝗢 𝗞𝗛𝗘𝗟𝗧𝗘 𝗞𝗛𝗘𝗟𝗧𝗘 𝗨𝗦𝗞𝗘 𝗠𝗨𝗛 𝗠𝗘 𝗔𝗣𝗡𝗔 𝗟𝗢𝗗𝗔 𝗗𝗘 𝗗𝗨𝗡𝗚𝗔☝🏻☝🏻😬",
"𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
 "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗘 𝗕𝗛𝗢𝗦𝗗𝗘 𝗠𝗘𝗜 𝗚𝗜𝗧𝗛𝗨𝗕 𝗗𝗔𝗟 𝗞𝗘 𝗔𝗣𝗡𝗔 𝗕𝗢𝗧 𝗛𝗢𝗦𝗧 𝗞𝗔𝗥𝗨𝗡𝗚𝗔𝗔 🤩👊👤😍",
"𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗘𝗥𝗔 𝗟𝗨𝗡𝗗 𝗞𝗔𝗔𝗟𝗔",
"𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 ", 
"𝐭𝐞𝐫𝐢 𝐯𝐚𝐡𝐞𝐞𝐧 𝐤𝐨 𝐚𝐩𝐧𝐞 𝐥𝐮𝐧𝐝 𝐩𝐫 𝐢𝐭𝐧𝐚 𝐣𝐡𝐮𝐥𝐚𝐚𝐮𝐧𝐠𝐚 𝐤𝐢 𝐣𝐡𝐮𝐥𝐭𝐞 𝐣𝐡𝐮𝐥𝐭𝐞 𝐡𝐢 𝐛𝐚𝐜𝐡𝐚 𝐩𝐚𝐢𝐝𝐚 𝐤𝐫 𝐝𝐞𝐠𝐢 💦💋",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞 ꜱ𝐜𝐨𝐨𝐭𝐞𝐫 𝐝𝐚𝐚𝐥 𝐝𝐮𝐠𝐚👅",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐚𝐢ꜱ𝐞 𝐜𝐡𝐨𝐝𝐚 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐚 𝐛𝐞𝐝 𝐩𝐞𝐡𝐢 𝐦𝐮𝐭𝐡 𝐝𝐢𝐚 💦💦💦💦",
    " 𝐚𝐫𝐞 𝐫𝐞 𝐦𝐞𝐫𝐞 𝐛𝐞𝐭𝐞 𝐤𝐲𝐨𝐮𝐧 ꜱ𝐩𝐞𝐞𝐝 𝐩𝐚𝐤𝐚𝐝 𝐧𝐚 𝐩𝐚𝐚𝐚 𝐫𝐚𝐡𝐚 𝐚𝐩𝐧𝐞 𝐛𝐚𝐚𝐩 𝐤𝐚 𝐡𝐚𝐡𝐚𝐡🤣🤣",
    " MALUM NA PHR KESE LETA HU M TERI MA KI CHUT TAPA TAPPPPP",
    " 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐚 𝐢𝐭𝐧𝐚 𝐜𝐡𝐨𝐝𝐮𝐧𝐠𝐚 𝐤𝐢 𝐭𝐮 𝐜𝐚𝐡 𝐤𝐞 𝐛𝐡𝐢 𝐰𝐨 𝐦𝐚ꜱ𝐭 𝐜𝐡𝐮𝐝𝐚𝐢 ꜱ𝐞 𝐝𝐮𝐫 𝐧𝐡𝐢 𝐣𝐚 𝐩𝐚𝐲𝐞𝐠𝐚𝐚 😏😏🤩😍",
    "�𝐞𝐫𝐢 𝐦𝐚𝐚 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐠𝐢𝐭𝐡𝐮𝐛 𝐝𝐚𝐥 𝐤𝐞 𝐚𝐩𝐧𝐚 𝐛𝐨𝐭 𝐡𝐨ꜱ𝐭 𝐤𝐚𝐫𝐮𝐧𝐠𝐚𝐚 🤩👊👤😍",
    " 𝐭𝐞𝐫𝐢 𝐛𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐮𝐭 𝐤𝐚𝐚𝐥𝐢🙁🤣💥",
    "𝐠𝐚𝐥𝐢 𝐠𝐚𝐥𝐢 𝐦𝐞 𝐫𝐞𝐡𝐭𝐚 𝐡𝐞 ꜱ𝐚𝐧𝐝 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝 𝐝𝐚𝐥𝐚 𝐨𝐫 𝐛𝐚𝐧𝐚 𝐝𝐢𝐚 𝐫𝐚𝐧𝐝 🤤🤣",
    " 𝐫𝐚𝐧𝐝𝐢𝐤𝐞 𝐛𝐚𝐜𝐡𝐡𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 𝐜𝐡𝐨𝐝𝐮 𝐜𝐡𝐚𝐥 𝐧𝐢𝐤𝐚𝐥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐚𝐩𝐩𝐥𝐞 𝐤𝐚 𝟏𝟖𝐰 𝐰𝐚𝐥𝐚 𝐜𝐡𝐚𝐫𝐠𝐞𝐫 🔥🤩",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    " 𝐭𝐞𝐫𝐢 𝐦𝐮𝐦𝐦𝐲 𝐤𝐢 𝐜𝐡𝐮𝐭 𝐦𝐞𝐢 𝐭𝐞𝐫𝐞 𝐥𝐚𝐧𝐝 𝐤𝐨 𝐝𝐚𝐥 𝐤𝐞 𝐤𝐚𝐚𝐭 𝐝𝐮𝐧𝐠𝐚 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝 🔪😂🔥",
    " 𝐭𝐞𝐫𝐢 𝐛𝐚𝐡𝐞𝐧 𝐤𝐞 𝐛𝐡𝐨ꜱ𝐝𝐞 𝐦𝐞𝐢 𝐡𝐚𝐢𝐫 𝐝𝐫𝐲𝐞𝐫 𝐜𝐡𝐚𝐥𝐚 𝐝𝐮𝐧𝐠𝐚𝐚💥🔥🔥",
    "ꜱ𝐮𝐚𝐫 𝐤𝐞 𝐩𝐢𝐥𝐥𝐞 𝐭𝐞𝐫𝐢 𝐦𝐚𝐚𝐤𝐨 ꜱ𝐚𝐝𝐚𝐤 𝐩𝐫 𝐥𝐢𝐭𝐚𝐤𝐞 𝐜𝐡𝐨𝐝 𝐝𝐮𝐧𝐠𝐚 😂😆🤤",
    " 𝐓𝐄𝐑𝐈 𝐌𝐀𝐀 𝐊𝐄 𝐁𝐇𝐎𝐒𝐃𝐄 𝐌𝐄 𝐀𝐂 𝐋𝐀𝐆𝐀 𝐃𝐔𝐍𝐆𝐀 𝐒𝐀𝐀𝐑𝐈 𝐆𝐀𝐑𝐌𝐈 𝐍𝐈𝐊𝐀𝐋 𝐉𝐀𝐀𝐘𝐄𝐆𝐈",
    " 𝗧𝗘𝗥𝗜 𝗕𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 𝗨𝗦𝗘𝗥𝗕𝗢𝗧 𝗟𝗔𝗚𝗔𝗔𝗨𝗡𝗚𝗔 𝗦𝗔𝗦𝗧𝗘 𝗦𝗣𝗔𝗠 𝗞𝗘 𝗖𝗛𝗢𝗗𝗘",
    "𝐓𝐄𝐑𝐈 𝐌𝐔𝐌𝐌𝐘 𝐀𝐔𝐑 𝐁𝐀𝐇𝐄𝐍 𝐊𝐎 𝐃𝐀𝐔𝐃𝐀 𝐃𝐀𝐔𝐃𝐀 𝐍𝐄 𝐂𝐇𝐎𝐃𝐔𝐍𝐆𝐀 𝐔𝐍𝐊𝐄 𝐍𝐎 𝐁𝐎𝐋𝐍𝐄 𝐏𝐄 𝐁𝐇𝐈 𝐋𝐀𝐍𝐃 𝐆𝐇𝐔𝐒𝐀 𝐃𝐔𝐍𝐆𝐀 𝐀𝐍𝐃𝐄𝐑 𝐓𝐀𝐊 😎😎🤣🔥",
    "�𝐞𝐫𝐢 𝐠𝐟 𝐡𝐞 𝐛𝐚𝐝𝐢 ꜱ𝐞𝐱𝐲 𝐮ꜱ𝐤𝐨 𝐩𝐢𝐥𝐚𝐤𝐞 𝐜𝐡𝐨𝐨𝐝𝐞𝐧𝐠𝐞 𝐩𝐞𝐩ꜱ𝐢",
    " 𝐭𝐞𝐫𝐚 𝐩𝐞𝐡𝐥𝐚 𝐛𝐚𝐚𝐩 𝐡𝐮 𝐦𝐚𝐝𝐚𝐫𝐜𝐡𝐨𝐝",
    " 𝐓𝐎𝐇𝐀𝐑 𝐁𝐀𝐇𝐈𝐍 𝐂𝐇𝐎𝐃𝐔 𝐁𝐁𝐀𝐇𝐄𝐍 𝐊𝐄 𝐋𝐀𝐖𝐃𝐄 𝐔𝐒𝐌𝐄 𝐌𝐈𝐓𝐓𝐈 𝐃𝐀𝐋 𝐊𝐄 𝐂𝐄𝐌𝐄𝐍𝐓 𝐒𝐄 𝐁𝐇𝐀𝐑 𝐃𝐔 🏠🤢🤩💥",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗠𝗘 ✋ 𝗛𝗔𝗧𝗧𝗛 𝗗𝗔𝗟𝗞𝗘 👶 𝗕𝗔𝗖𝗖𝗛𝗘 𝗡𝗜𝗞𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 😍",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗞𝗜𝗗𝗭 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗖𝗛𝗢𝗗 𝗖𝗛𝗢𝗗𝗞𝗘 𝗧𝗘𝗥𝗥 𝗟𝗜𝗬𝗘 𝗕𝗛𝗔𝗜 𝗗𝗘𝗗𝗜𝗬𝗔",
    " 𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    " 𝗦𝗨𝗔𝗥 𝗞𝗘 𝗣𝗜𝗟𝗟𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗦𝗔𝗗𝗔𝗞 𝗣𝗥 𝗟𝗜𝗧𝗔𝗞𝗘 𝗖𝗛𝗢𝗗 𝗗𝗨𝗡𝗚𝗔 😂😆🤤",
    " 𝗧𝗘𝗥𝗜 𝗜𝗧𝗘𝗠 𝗞𝗜 𝗚𝗔𝗔𝗡𝗗 𝗠𝗘 𝗟𝗨𝗡𝗗 𝗗𝗔𝗔𝗟𝗞𝗘,𝗧𝗘𝗥𝗘 𝗝𝗔𝗜𝗦𝗔 𝗘𝗞 𝗢𝗥 𝗡𝗜𝗞𝗔𝗔𝗟 𝗗𝗨𝗡𝗚𝗔 𝗠𝗔̂𝗔̂𝗗𝗔𝗥𝗖𝗛Ø𝗗😆🤤💋",
    "⏤ 𝗔𝗕𝗘 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗔 𝗕𝗛𝗢𝗦𝗗𝗔 𝗠𝗔𝗗𝗘𝗥𝗖𝗛𝗢𝗢𝗗 𝗞𝗥 𝗣𝗜𝗟𝗟𝗘 𝗣𝗔𝗣𝗔 𝗦𝗘 𝗟𝗔𝗗𝗘𝗚𝗔 𝗧𝗨 😼😂🤤",
    "⏤͟  𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀ 𝗞𝗢 𝗜𝗧𝗡𝗔 𝗖𝗛𝗢𝗗𝗨𝗡𝗚𝗔 𝗞𝗜 𝗦𝗔𝗣𝗡𝗘 𝗠𝗘𝗜 𝗕𝗛𝗜 𝗠𝗘𝗥𝗜 𝗖𝗛𝗨𝗗𝗔𝗜 𝗬𝗔𝗔𝗗 𝗞𝗔𝗥𝗘𝗚𝗜 𝗥Æ𝗡𝗗𝗜 🥳😍👊💥",
    " 𝗧𝗘𝗥𝗜 𝗕𝗘́𝗛𝗘𝗡 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧𝗛 𝗠𝗘 𝗠𝗨𝗧𝗛𝗞𝗘 𝗙𝗔𝗥𝗔𝗥 𝗛𝗢𝗝𝗔𝗩𝗨𝗡𝗚𝗔 𝗛𝗨𝗜 𝗛𝗨𝗜 𝗛𝗨𝗜",
    "𝗔𝗣𝗡𝗜 𝗔𝗠𝗠𝗔 𝗦𝗘 𝗣𝗨𝗖𝗛𝗡𝗔 𝗨𝗦𝗞𝗢 𝗨𝗦 𝗞𝗔𝗔𝗟𝗜 𝗥𝗔𝗔𝗧 𝗠𝗘𝗜 𝗞𝗔𝗨𝗡 𝗖𝗛𝗢𝗗𝗡𝗘𝗘 𝗔𝗬𝗔 𝗧𝗛𝗔𝗔𝗔! 𝗧𝗘𝗥𝗘 𝗜𝗦 𝗣𝗔𝗣𝗔 𝗞𝗔 𝗡𝗔𝗔𝗠 𝗟𝗘𝗚𝗜 😂👿😳",
    "𝗧𝗘𝗥𝗜 𝗠𝗨𝗠𝗠𝗬 𝗞𝗜 𝗖𝗛𝗨𝗨́𝗧 𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "𝗦𝗔𝗕 𝗕𝗢𝗟𝗧𝗘 𝗠𝗨𝗝𝗛𝗞𝗢 𝗣𝗔𝗣𝗔 𝗞𝗬𝗢𝗨𝗡𝗞𝗜 𝗠𝗘𝗡𝗘 𝗕𝗔𝗡𝗔𝗗𝗜𝗔 𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗣𝗥𝗘𝗚𝗡𝗘𝗡𝗧 🤣🤣",
    "𝗧𝗘𝗥𝗜 𝗠𝗔́𝗔̀𝗞𝗢 𝗢𝗡𝗟𝗜𝗡𝗘 𝗢𝗟𝗫 𝗣𝗘 𝗕𝗘𝗖𝗛𝗨𝗡𝗚𝗔 𝗔𝗨𝗥 𝗣𝗔𝗜𝗦𝗘 𝗦𝗘 𝗧𝗘𝗥𝗜 𝗕𝗔𝗛𝗘𝗡 𝗞𝗔 𝗞𝗢𝗧𝗛𝗔 𝗞𝗛𝗢𝗟 𝗗𝗨𝗡𝗚𝗔 😎🤩😝😍",
    "u@   SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "😍👊💥up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA",
    "uW   TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI",
    "uF   SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "ui   APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    " TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uV   TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "u|   TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "uM   TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋�I   GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣�",
    "NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA�;KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "MAA KAA BJSODAAA� MADARXHODDDz TERIUUI MAAA KAA BHSODAAAz-TERIIIIII BEHENNNN KO CHODDDUUUU MADARXHODDDDz NIKAL MADARCHODz RANDI KE BACHEz TERA MAA MERI FANz TERI SEXY BAHEN KI CHUT",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "NSHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER�NABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGAuF   TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩uC   TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫uV   TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "uE   TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "ub   TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "u]   TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "u   TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "uY   TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "up   TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "ui   TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "ug   TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "uZ   SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "uZ   TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "u,   TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    ],
    # SANG MATA MESSAGES
    "sangmata": [
        "**🔍 Checking user history...**",
        "**📊 Analyzing past data...**",
        "**🕵️ Investigating user details...**",
        "**📈 Fetching historical records...**",
    ]
}

# ===================== USER INFO MANAGER =====================
class UserInfoManager:
    def __init__(self):
        self.user_cache = {}
        self.username_cache = {}
        self.lock = asyncio.Lock()
    
    async def get_user_info(self, client, target_id):
        """Get user info with shared cache - ALL BOTS USE SAME CACHE"""
        async with self.lock:
            if target_id in self.user_cache:
                return self.user_cache[target_id]
            
            try:
                user = await client.get_entity(target_id)
                
                # Get username
                username = None
                if hasattr(user, 'username') and user.username:
                    username = user.username
                    self.username_cache[target_id] = username
                
                # Get display name
                display_name = ""
                if hasattr(user, 'first_name'):
                    display_name = user.first_name
                    if hasattr(user, 'last_name') and user.last_name:
                        display_name = f"{user.first_name} {user.last_name}"
                
                # Clean special characters
                display_name = re.sub(r'[^\w\s@.-]', '', display_name)
                
                # Create clickable tag
                if username:
                    clickable = f"@{username}"
                else:
                    clickable = f"[{display_name}](tg://user?id={target_id})"
                
                self.user_cache[target_id] = (display_name, clickable, username)
                return display_name, clickable, username
                
            except Exception as e:
                print(f"⚠️ Failed to fetch user {target_id}: {e}")
                # Try to get from username cache if available
                if target_id in self.username_cache:
                    username = self.username_cache[target_id]
                    return f"User{target_id}", f"@{username}", username
                
                # Fallback
                return f"User{target_id}", f"[User](tg://user?id={target_id})", None

# Global user info manager
user_manager = UserInfoManager()
sangmata_bot = SangMataBot()

# ===================== ULTRA BOT CLASS =====================
class UltraPerfectBot:
    def __init__(self):
        self.bots = {}
        self.active_tasks = {}
        self.reply_raids = {}
        self.flirt_raids = {}
        self.boy_raids = {}
        self.girl_raids = {}
        self.abuse_raids = {}
        self.admins = load_admins()
        self.blocked_users = load_blocked_users()
        self.start_time = time.time()
        self.total_messages = 0
        self.bot_start_images = {}
        
        for i in range(1, len(BOT_TOKENS) + 1):
            self.bot_start_images[i] = START_IMAGES[(i-1) % len(START_IMAGES)]
    
    def is_owner(self, user_id):
        return user_id == OWNER_ID
    
    def is_admin(self, user_id):
        return user_id in self.admins
    
    def add_admin(self, admin_id):
        self.admins.add(admin_id)
        save_admins(self.admins)
    
    def remove_admin(self, admin_id):
        if admin_id != OWNER_ID:
            self.admins.discard(admin_id)
            save_admins(self.admins)
    
    def block_user(self, user_id):
        self.blocked_users.add(user_id)
        save_blocked_users(self.blocked_users)
    
    def unblock_user(self, user_id):
        self.blocked_users.discard(user_id)
        save_blocked_users(self.blocked_users)
    
    def is_blocked(self, user_id):
        return user_id in self.blocked_users
    
    def can_target_user(self, sender_id, target_id):
        if self.is_owner(sender_id):
            return True
        if self.is_owner(target_id) or target_id in self.admins:
            return False
        return True
    
    def get_bot_emoji(self, bot_num):
        emojis = BOT_EMOJIS.get(bot_num, ["🔥"])
        return random.choice(emojis)

# ===================== TARGET EXTRACTOR =====================
async def extract_target(event, parts, client):
    """Extract target with proper user info - NO ID IN OUTPUT"""
    target_id = None
    target_input = ""
    
    # Method 1: Reply to message
    if event.is_reply:
        try:
            reply_msg = await event.get_reply_message()
            if reply_msg:
                target_id = reply_msg.sender_id
                # Add to SangMata history
                try:
                    user = reply_msg.sender
                    if user:
                        sangmata_bot.add_user_history(
                            user.id,
                            f"{user.first_name} {user.last_name if user.last_name else ''}".strip(),
                            user.username if hasattr(user, 'username') else None
                        )
                except:
                    pass
        except:
            pass
    
    # Method 2: Check command arguments
    if not target_id and len(parts) > 1:
        for part in parts[1:]:
            # Skip count numbers
            if part.isdigit() and len(part) <= 4:
                continue
            
            if part.startswith('@'):
                target_input = part
                try:
                    target_entity = await client.get_entity(target_input)
                    target_id = target_entity.id
                    # Add to SangMata history
                    sangmata_bot.add_user_history(
                        target_id,
                        f"{target_entity.first_name} {target_entity.last_name if hasattr(target_entity, 'last_name') else ''}".strip(),
                        target_entity.username if hasattr(target_entity, 'username') else None
                    )
                except:
                    pass
                break
            elif part.isdigit() and len(part) > 5:
                try:
                    target_id = int(part)
                    # Try to get entity for SangMata
                    try:
                        target_entity = await client.get_entity(target_id)
                        sangmata_bot.add_user_history(
                            target_id,
                            f"{target_entity.first_name} {target_entity.last_name if hasattr(target_entity, 'last_name') else ''}".strip(),
                            target_entity.username if hasattr(target_entity, 'username') else None
                        )
                    except:
                        pass
                except:
                    pass
                break
    
    return target_id

def extract_count(parts):
    """Extract count number from command parts"""
    count = 100
    
    for part in parts[1:]:
        if part.isdigit() and len(part) <= 4:
            count = min(int(part), MAX_PER_RUN)
            break
        elif part.lower().endswith('k'):
            try:
                num = float(part[:-1]) * 1000
                count = min(int(num), MAX_PER_RUN)
                break
            except:
                pass
    
    return count

# ===================== SANG MATA COMMANDS =====================
async def sangmata_handler(event, parts, client, bot_num, system):
    """SangMata - Check user history"""
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified! Reply to user or use @username**")
        return
    
    # Get user info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
        
        # Get history
        name_history = sangmata_bot.get_name_history(target_id)
        username_history = sangmata_bot.get_username_history(target_id)
        
        # Create response
        response = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│     🔍 **SANG MATA BOT**     │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

**👤 Target:** {clickable_tag}
**🆔 User ID:** `{target_id}`
━━━━━━━━━━━━━━━━━━━━━━━━━━━

**📝 NAME HISTORY:**
"""
        
        if name_history:
            for i, record in enumerate(name_history[:5], 1):  # Show last 5 records
                response += f"{i}. [{record['date']}] {record['name']}\n"
        else:
            response += "No name history found\n"
        
        response += "\n**📛 USERNAME HISTORY:**\n"
        
        if username_history:
            for i, record in enumerate(username_history[:5], 1):  # Show last 5 records
                response += f"{i}. [{record['date']}] @{record['username']}\n"
        else:
            if username:
                response += f"1. [{ran_date()}] @{username}\n"
            else:
                response += "No username history found\n"
        
        response += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━
**🔍 Total Records:**
• Names: {len(name_history) if name_history else 0}
• Usernames: {len(username_history) if username_history else 0}

**👑 Owner:** @TAKEKISSSSS
"""
        
        await event.reply(response, parse_mode='md')
        
    except Exception as e:
        await event.reply(f"**❌ Error:** Could not fetch user history\n`{str(e)[:50]}`")

async def check_name_handler(event, parts, client, bot_num, system):
    """Check name history"""
    await sangmata_handler(event, parts, client, bot_num, system)

async def check_username_handler(event, parts, client, bot_num, system):
    """Check username history"""
    await sangmata_handler(event, parts, client, bot_num, system)

async def check_brain_handler(event, parts, client, bot_num, system):
    """Check brain - Fun command"""
    if not system.is_admin(event.sender_id):
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        if event.is_reply:
            reply_msg = await event.get_reply_message()
            if reply_msg:
                try:
                    await reply_msg.reply("**🧠 Brain Scan Result:**\n**Status:** ❌ NO BRAIN FOUND\n**Capacity:** 0%\n**IQ:** N/A")
                except:
                    await event.reply("**🧠 Brain Scan Result:**\n**Status:** ❌ NO BRAIN FOUND")
        else:
            await event.reply("**🧠 Brain Scan Result:**\n**Status:** ❌ NO BRAIN FOUND")
        return
    
    # Get user info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
        
        # Generate random brain stats
        brain_status = random.choice(["❌ NO BRAIN FOUND", "⚠️ DAMAGED", "✅ FUNCTIONAL", "🔥 OVERHEATING"])
        capacity = random.randint(0, 100)
        iq = random.randint(0, 150)
        
        response = f"""
**🧠 BRAIN SCAN REPORT**

**👤 Target:** {clickable_tag}
**🔍 Status:** {brain_status}
**💾 Capacity:** {capacity}%
**🧪 IQ Level:** {iq}
**📊 Intelligence:** {'VERY LOW' if iq < 70 else 'LOW' if iq < 90 else 'AVERAGE' if iq < 110 else 'HIGH' if iq < 130 else 'GENIUS'}

**💡 Recommendation:** {'Needs brain transplant' if brain_status == '❌ NO BRAIN FOUND' else 'Needs repair' if brain_status == '⚠️ DAMAGED' else 'Normal' if iq > 90 else 'Needs education'}
"""
        await event.reply(response, parse_mode='md')
    except:
        await event.reply("**🧠 Brain Scan Result:**\n**Status:** ❌ NO BRAIN FOUND")

async def search_id_handler(event, parts, client, bot_num, system):
    """Search user by ID"""
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    if len(parts) < 2:
        await event.reply("**❌ Usage:** `.sid <user_id>`")
        return
    
    try:
        target_id = int(parts[1])
        
        # Try to get user info
        try:
            display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
            
            # Get history
            name_history = sangmata_bot.get_name_history(target_id)
            username_history = sangmata_bot.get_username_history(target_id)
            
            response = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│     🔍 **ID SEARCH**     │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

**👤 Found:** {clickable_tag}
**🆔 User ID:** `{target_id}`
━━━━━━━━━━━━━━━━━━━━━━━━━━━

**📝 LAST KNOWN NAME:**
"""
            
            if name_history:
                last_record = name_history[-1]
                response += f"[{last_record['date']}] {last_record['name']}\n"
            else:
                response += f"[{ran_date()}] {display_name}\n"
            
            response += "\n**📛 LAST KNOWN USERNAME:**\n"
            
            if username_history:
                last_record = username_history[-1]
                response += f"[{last_record['date']}] @{last_record['username']}\n"
            else:
                if username:
                    response += f"[{ran_date()}] @{username}\n"
                else:
                    response += "No username found\n"
            
            response += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━
**👑 Owner:** @TAKEKISSSSS
"""
            
            await event.reply(response, parse_mode='md')
            
        except Exception as e:
            await event.reply(f"**❌ Error:** Could not find user with ID `{target_id}`\n`{str(e)[:50]}`")
            
    except ValueError:
        await event.reply("**❌ Invalid ID format!**")

# ===================== RAID HANDLERS =====================
async def raid_handler(event, parts, client, bot_num, system, raid_type, raid_name):
    """Raid handler with SHARED user info"""
    if not system.is_admin(event.sender_id):
        if system.is_owner(event.sender_id):
            pass
        else:
            await event.reply("**❌ This command is for Admins only!**")
            return
    
    count = extract_count(parts)
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified!**")
        return
    
    if not system.can_target_user(event.sender_id, target_id):
        if not system.is_owner(event.sender_id):
            await event.reply("**❌ You cannot target owner or other admins!**")
            return
    
    # Get user info from SHARED manager
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
        
        # If we have username, format as @username
        if username:
            tag_display = f"@{username}"
        else:
            tag_display = clickable_tag
        
    except Exception as e:
        print(f"❌ Failed to get user info: {e}")
        tag_display = f"[User](tg://user?id={target_id})"
    
    task_key = f"{event.chat_id}_{bot_num}_{raid_type}_{target_id}"
    if task_key in system.active_tasks:
        try:
            system.active_tasks[task_key].cancel()
        except:
            pass
    
    start_msg = await event.reply(f"**🚀 {raid_name} starting on {tag_display}...**", parse_mode='md')
    
    async def execute_raid():
        messages = MESSAGE_DATABASE.get(raid_type, ["**{emoji}**"])
        sent_count = 0
        
        for i in range(count):
            try:
                emoji = system.get_bot_emoji(bot_num)
                msg = random.choice(messages).format(emoji=emoji)
                
                # FORMAT MESSAGE PROPERLY
                if username:  # If we have username
                    message_to_send = f"💎 @{username}\n{msg}"
                else:  # If no username
                    message_to_send = f"💎 {clickable_tag}\n{msg}"
                
                try:
                    await client.send_message(event.chat_id, message_to_send, parse_mode='md')
                    system.total_messages += 1
                    sent_count += 1
                except Exception as e:
                    if "wait" in str(e).lower() or "internal" in str(e).lower():
                        await asyncio.sleep(5)
                        continue
                    elif "USERNAME_NOT_OCCUPIED" in str(e):
                        # If @username fails, use clickable format
                        message_to_send = f"💎 {clickable_tag}\n{msg}"
                        await client.send_message(event.chat_id, message_to_send, parse_mode='md')
                        system.total_messages += 1
                        sent_count += 1
                
                if sent_count % 10 == 0:
                    progress = (sent_count / count) * 100
                    try:
                        await start_msg.edit(f"**📊 {raid_name}:** {sent_count}/{count} ({progress:.0f}%)")
                    except:
                        pass
                
                await asyncio.sleep(DELAY_SECONDS)
                
            except Exception as e:
                if "wait" in str(e).lower() or "internal" in str(e).lower():
                    await asyncio.sleep(5)
                    continue
                else:
                    break
        
        try:
            await start_msg.edit(f"**✅ {raid_name} completed on {tag_display}!**\n**📊 Sent:** {sent_count} messages", parse_mode='md')
        except:
            pass
    
    task = asyncio.create_task(execute_raid())
    system.active_tasks[task_key] = task

# ===================== REPLY RAID HANDLER =====================
async def replyraid_handler(event, parts, client, bot_num, system, raid_type, raid_name):
    """Reply raid handler with clickable tags"""
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified!**")
        return
    
    if not system.can_target_user(event.sender_id, target_id):
        if not system.is_owner(event.sender_id):
            await event.reply("**❌ You cannot target owner or other admins!**")
            return
    
    # Get user display info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
    except:
        display_name = "User"
        clickable_tag = "[User](tg://user?id=0)"
        username = None
    
    # Set raid
    raid_dict = None
    if raid_name == "🔄 REPLY RAID":
        raid_dict = system.reply_raids
    elif raid_name == "💞 FLIRT RAID":
        raid_dict = system.flirt_raids
    elif raid_name == "🔥 BOY RAID":
        raid_dict = system.boy_raids
    elif raid_name == "💖 GIRL RAID":
        raid_dict = system.girl_raids
    elif raid_name == "💣 ABUSE RAID":
        raid_dict = system.abuse_raids
    
    if raid_dict:
        if event.chat_id in raid_dict:
            del raid_dict[event.chat_id]
        raid_dict[event.chat_id] = target_id
    
    await event.reply(f"**✅ {raid_name} activated on {clickable_tag}!**\n**Bot will auto-reply to their messages.**", parse_mode='md')

# ===================== ADMIN COMMANDS =====================
async def addadmin_handler(event, parts, client, bot_num, system):
    """Add admin handler"""
    if not system.is_owner(event.sender_id):
        await event.reply("**❌ Only owner can add admins!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified!**")
        return
    
    if target_id in system.admins:
        await event.reply("**❌ User is already an admin!**")
        return
    
    system.add_admin(target_id)
    
    # Get user display info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
    except:
        display_name = f"User({target_id})"
        clickable_tag = f"[User](tg://user?id={target_id})"
    
    await event.reply(f"**✅ Admin added successfully!**\n**👤 User:** {clickable_tag}", parse_mode='md')

async def remadmin_handler(event, parts, client, bot_num, system):
    """Remove admin handler"""
    if not system.is_owner(event.sender_id):
        await event.reply("**❌ Only owner can remove admins!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified!**")
        return
    
    if target_id == OWNER_ID:
        await event.reply("**❌ Cannot remove owner!**")
        return
    
    if target_id not in system.admins:
        await event.reply("**❌ User is not an admin!**")
        return
    
    system.remove_admin(target_id)
    
    # Get user display info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
    except:
        display_name = f"User({target_id})"
        clickable_tag = f"[User](tg://user?id={target_id})"
    
    await event.reply(f"**✅ Admin removed successfully!**\n**👤 User:** {clickable_tag}", parse_mode='md')

async def block_handler(event, parts, client, bot_num, system):
    """Block user handler"""
    if not system.is_owner(event.sender_id):
        await event.reply("**❌ Only owner can block users!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified!**")
        return
    
    if system.is_owner(target_id):
        await event.reply("**❌ Cannot block owner!**")
        return
    
    system.block_user(target_id)
    
    # Get user display info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
    except:
        display_name = f"User({target_id})"
        clickable_tag = f"[User](tg://user?id={target_id})"
    
    await event.reply(f"**✅ User blocked successfully!**\n**👤 User:** {clickable_tag}", parse_mode='md')

async def unblock_handler(event, parts, client, bot_num, system):
    """Unblock user handler"""
    if not system.is_owner(event.sender_id):
        await event.reply("**❌ Only owner can unblock users!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if not target_id:
        await event.reply("**❌ No target specified!**")
        return
    
    if not system.is_blocked(target_id):
        await event.reply("**❌ User is not blocked!**")
        return
    
    system.unblock_user(target_id)
    
    # Get user display info
    try:
        display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
    except:
        display_name = f"User({target_id})"
        clickable_tag = f"[User](tg://user?id={target_id})"
    
    await event.reply(f"**✅ User unblocked successfully!**\n**👤 User:** {clickable_tag}", parse_mode='md')

async def admins_handler(event, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    admin_list = f"**👑 Admin List ({len(system.admins)}):**\n\n"
    admin_list += f"**• Owner:** `{OWNER_ID}` (@TAKEKISSSSS)\n\n"
    
    count = 1
    for admin_id in system.admins:
        if admin_id != OWNER_ID:
            admin_list += f"**{count}.** `{admin_id}`\n"
            count += 1
    
    await event.reply(admin_list)

# ===================== DELAY HANDLER =====================
async def delay_handler(event, parts, system):
    """Set delay - OWNER ONLY"""
    global DELAY_SECONDS
    
    if not system.is_owner(event.sender_id):
        await event.reply("**❌ Only owner can set delay!**")
        return
    
    if len(parts) < 2:
        await event.reply(f"**⏱️ Current delay:** {DELAY_SECONDS}s")
        return
    
    try:
        new_delay = float(parts[1])
        if new_delay < 0.000000000000001:
            new_delay = 0.000000000000001
        
        DELAY_SECONDS = new_delay
        await event.reply(f"**✅ Delay set to:** {DELAY_SECONDS}s")
    except:
        await event.reply("**❌ Invalid delay value!**")

# ===================== OTHER HANDLERS =====================
async def ping_handler(event, bot_num, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    start = time.time()
    await event.reply("**🏓 Testing speed...**")
    end = time.time()
    latency = (end - start) * 1000
    
    await event.reply(f"**🏓 PONG!**\n**⚡ Latency:** {latency:.0f}ms\n**🤖 Bot:** {bot_num}")

async def stats_handler(event, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    uptime = time.time() - system.start_time
    hours = int(uptime // 3600)
    minutes = int((uptime % 3600) // 60)
    seconds = int(uptime % 60)
    
    # Calculate messages per minute
    total_minutes = uptime / 60
    mpm = system.total_messages / total_minutes if total_minutes > 0 else 0
    
    stats = f"""
**📊 ULTRA BOT STATS v8.2**

**🤖 Active Bots:** {len(system.bots)}
**⚡ Messages Sent:** {system.total_messages}
**📈 Messages/Minute:** {mpm:.1f}
**⏱️ Uptime:** {hours}h {minutes}m {seconds}s
**🎯 Active Raids:** {len(system.active_tasks)}

**👥 User Management:**
• **Admins:** {len(system.admins)}
• **Blocked Users:** {len(system.blocked_users)}
• **SangMata Records:** {len(sangmata_bot.name_history)}

**⚡ Settings:**
• **Delay:** {DELAY_SECONDS}s
• **Access:** Admin Only

**👑 Owner:** @TAKEKISSSSS
"""
    await event.reply(stats)

async def bots_handler(event, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    report = f"**🤖 Active Bots ({len(system.bots)}):**\n\n"
    
    for num, bot_client in system.bots.items():
        try:
            me = await bot_client.get_me()
            emoji = random.choice(BOT_EMOJIS.get(num, ["🔥"]))
            report += f"**• Bot {num}:** @{me.username} {emoji}\n"
        except:
            report += f"**• Bot {num}:** OFFLINE\n"
    
    await event.reply(report)

async def help_handler(event, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    help_text = """
**⚡ ULTRA BOT COMMANDS v8.2**

**🔥 RAID COMMANDS:**
• `.rb @user 100` - Roast boy
• `.rg @user 100` - Roast girl
• `.ra @user 100` - Abuse raid
• `.fg @user 100` - Flirt

**🎯 AUTO-REPLY RAIDS:**
• `.rr @user` - Reply raid
• `.fr @user` - Flirt raid
• `.br @user` - Boy raid
• `.gr @user` - Girl raid
• `.ar @user` - Abuse raid

**🔍 SANG MATA COMMANDS:**
• `.sg @user` - Check user history
• `.sid 123456` - Search user by ID
• `.cn @user` - Check name history
• `.cu @user` - Check username history
• `.cb @user` - Check brain (fun)

**👑 ADMIN COMMANDS (Owner only):**
• `.adda @user` - Add admin
• `.rema @user` - Remove admin
• `.block @user` - Block user
• `.unblock @user` - Unblock user
• `.admins` - Admin list

**⚡ CONTROL:**
• `.stop` - Stop all raids
• `.ping` - Test bot
• `.stats` - System stats
• `.bots` - Bot status
• `.dly X` - Set delay (Owner only)

**💣 SPECIAL:**
• `.r100 @user` - Ultra 100x raid
• `.nuke` - Nuke raid (500 messages)

**👑 Owner:** @TAKEKISSSSS
"""
    await event.reply(help_text)

async def stop_handler(event, bot_num, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    stopped = 0
    
    for key in list(system.active_tasks.keys()):
        if str(event.chat_id) in key:
            try:
                system.active_tasks[key].cancel()
                stopped += 1
            except:
                pass
            del system.active_tasks[key]
    
    # Clear all raid types
    raid_dicts = [
        system.reply_raids,
        system.flirt_raids,
        system.boy_raids,
        system.girl_raids,
        system.abuse_raids
    ]
    
    for raid_dict in raid_dicts:
        if event.chat_id in raid_dict:
            del raid_dict[event.chat_id]
            stopped += 1
    
    await event.reply(f"**✅ Stopped {stopped} active tasks/raids**")

# ===================== OTHER COMMANDS =====================
async def r100_handler(event, parts, client, bot_num, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    target_id = await extract_target(event, parts, client)
    
    if target_id:
        try:
            display_name, clickable_tag, username = await user_manager.get_user_info(client, target_id)
        except:
            display_name = "User"
            clickable_tag = "[User](tg://user?id=0)"
            username = None
    else:
        clickable_tag = ""
        username = None
    
    task_key = f"{event.chat_id}_{bot_num}_r100"
    if task_key in system.active_tasks:
        try:
            system.active_tasks[task_key].cancel()
        except:
            pass
    
    start_msg = await event.reply("**💣 ULTRA 100x starting...**")
    
    async def execute_r100():
        sent_count = 0
        for i in range(100):
            try:
                emoji = system.get_bot_emoji(bot_num)
                if username:
                    await client.send_message(event.chat_id, f"💎 @{username}\n**ULTRA RAID 100x ⚡**", parse_mode='md')
                elif clickable_tag:
                    await client.send_message(event.chat_id, f"💎 {clickable_tag}\n**ULTRA RAID 100x ⚡**", parse_mode='md')
                else:
                    await client.send_message(event.chat_id, f"{emoji}\n**ULTRA RAID 100x ⚡**")
                system.total_messages += 1
                sent_count += 1
                
                if sent_count % 20 == 0:
                    await start_msg.edit(f"**📊 Progress:** {sent_count}/100")
                
                await asyncio.sleep(DELAY_SECONDS)
                    
            except Exception as e:
                if "wait" in str(e).lower() or "internal" in str(e).lower():
                    await asyncio.sleep(5)
                    continue
                else:
                    break
        
        await start_msg.edit(f"**✅ ULTRA 100x completed!**\n**📊 Sent:** {sent_count} messages")
    
    task = asyncio.create_task(execute_r100())
    system.active_tasks[task_key] = task

async def nuke_handler(event, parts, client, bot_num, system):
    if not system.is_admin(event.sender_id):
        await event.reply("**❌ This command is for Admins only!**")
        return
    
    task_key = f"{event.chat_id}_nuke"
    if task_key in system.active_tasks:
        try:
            system.active_tasks[task_key].cancel()
        except:
            pass
    
    start_msg = await event.reply("**💥 NUKE starting...**")
    
    async def execute_nuke():
        sent_count = 0
        for i in range(500):
            try:
                emoji = random.choice(["💥", "🔥", "👊", "💢", "🖕"])
                await client.send_message(event.chat_id, f"{emoji}\n**💥 ULTRA NUKE ACTIVATED 💥**")
                system.total_messages += 1
                sent_count += 1
                
                if sent_count % 50 == 0:
                    await start_msg.edit(f"**💣 NUKE:** {sent_count}/500")
                
                await asyncio.sleep(DELAY_SECONDS)
                    
            except Exception as e:
                if "wait" in str(e).lower() or "internal" in str(e).lower():
                    await asyncio.sleep(5)
                    continue
                else:
                    continue
        
        await start_msg.edit(f"**✅ NUKE completed!**\n**📊 Sent:** {sent_count} messages")
    
    task = asyncio.create_task(execute_nuke())
    system.active_tasks[task_key] = task

# ===================== STOP RAID HANDLERS =====================
async def stop_replyraid_handler(event, system):
    if event.chat_id in system.reply_raids:
        del system.reply_raids[event.chat_id]
        await event.reply("**✅ Reply raid stopped**")
    else:
        await event.reply("**❌ No active reply raid**")

async def stop_flirtraid_handler(event, system):
    if event.chat_id in system.flirt_raids:
        del system.flirt_raids[event.chat_id]
        await event.reply("**✅ Flirt raid stopped**")
    else:
        await event.reply("**❌ No active flirt raid**")

async def stop_boyraid_handler(event, system):
    if event.chat_id in system.boy_raids:
        del system.boy_raids[event.chat_id]
        await event.reply("**✅ Boy raid stopped**")
    else:
        await event.reply("**❌ No active boy raid**")

async def stop_girlraid_handler(event, system):
    if event.chat_id in system.girl_raids:
        del system.girl_raids[event.chat_id]
        await event.reply("**✅ Girl raid stopped**")
    else:
        await event.reply("**❌ No active girl raid**")

async def stop_abuseraid_handler(event, system):
    if event.chat_id in system.abuse_raids:
        del system.abuse_raids[event.chat_id]
        await event.reply("**✅ Abuse raid stopped**")
    else:
        await event.reply("**❌ No active abuse raid**")

# ===================== BOT CREATION =====================
async def create_ultra_bot(token, bot_num, system):
    if not token or not token.strip():
        return None
    
    print(f"⚡ [{bot_num}] Starting ULTRA bot...")
    
    try:
        client = TelegramClient(
            f'sessions/ultra_{bot_num}',
            API_ID,
            API_HASH,
            connection_retries=3,
            retry_delay=1
        )
        
        await client.start(bot_token=token)
        me = await client.get_me()
        
        print(f"✅ [{bot_num}] @{me.username} - ULTRA READY")
        system.bots[bot_num] = client
        
        # START COMMAND
        @client.on(events.NewMessage(pattern='/start'))
        async def start_handler(event):
            sender_id = event.sender_id
            
            if system.is_blocked(sender_id):
                return
            
            start_image = system.bot_start_images[bot_num]
            
            message_text = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│      ⚡ **ULTRA BOT v8.2** ⚡      │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

**👑 Owner:** [𝚃𝙰𝙺𝙴 𝙺𝙸𝚂𝚂](https://t.me/TAKEKISSSSS)
**🤖 Bot:** @{me.username}
**🎯 Bot Number:** #{bot_num}
**⚡ Status:** 𝙊𝙣𝙡𝙞𝙣𝙚 & 𝘼𝙘𝙩𝙞𝙫𝙚

**🔍 Features:** Raid + SangMata
**📢 Channel:** @TAKEKISSS
**🔰 Updates:** Regular

**⚠️ Commands are restricted to Admins only!**
**👑 Contact @TAKEKISSSSS for admin access**

━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
            
            buttons = [
                [Button.url("👑 𝗢𝗪𝗡𝗘𝗥", "https://t.me/TAKEKISSSSS"),
                 Button.url("📢 𝗖𝗛𝗔𝗡𝗡𝗘𝗟", "https://t.me/TAKEKISSS")],
                [Button.url("💖 𝗦𝗨𝗣𝗣𝗢𝗥𝗧", "https://t.me/TAKEKISSSSS"),
                 Button.url("⚡ 𝗦𝗧𝗔𝗧𝗨𝗦", "https://t.me/TAKEKISSSSS")]
            ]
            
            try:
                await event.client.send_file(
                    event.chat_id,
                    start_image,
                    caption=message_text,
                    buttons=buttons,
                    parse_mode='md'
                )
            except:
                await event.reply(message_text, buttons=buttons, parse_mode='md')
        
        # HELP COMMAND
        @client.on(events.NewMessage(pattern='/help'))
        async def help_command(event):
            sender_id = event.sender_id
            
            if system.is_blocked(sender_id):
                return
            
            if not system.is_admin(sender_id):
                if system.is_owner(sender_id):
                    pass
                else:
                    await event.reply("**❌ This command is for Admins only!**\n**👑 Contact @TAKEKISSSSS for access**")
                    return
            
            help_text = f"""
╭━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╮
│       ⚡ **𝗨𝗟𝗧𝗥𝗔 𝗛𝗘𝗟𝗣 v8.2** ⚡       │
╰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╯

**👑 Owner:** @TAKEKISSSSS
**🤖 Bot:** #{bot_num}
**⚡ Status:** 𝙐𝙇𝙏𝙍𝘼 𝘼𝘾𝙏𝙄𝙑𝙀

**🔥 RAID COMMANDS:**
`.rb @user 100` - Roast boy 🔥
`.rg @user 100` - Roast girl 💖
`.ra @user 100` - Abuse raid 💣
`.fg @user 100` - Flirt 💞

**🔍 SANG MATA:**
`.sg @user` - User history 🔍
`.sid 123456` - Search by ID 🆔
`.cb @user` - Check brain 🧠

**🎯 TARGETING:**
• **@username** - Clickable username tag
• **user_id** - Clickable name tag  
• **Reply** - Clickable user tag
• **No IDs in messages!**

**👑 Owner:** @TAKEKISSSSS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
            
            await event.reply(help_text, parse_mode='md')
        
        # ALL DOT COMMANDS
        @client.on(events.NewMessage(pattern=r'^\.'))
        async def ultra_handler(event):
            try:
                sender_id = event.sender_id
                
                if system.is_blocked(sender_id):
                    return
                
                if not system.is_admin(sender_id):
                    if system.is_owner(sender_id):
                        pass
                    else:
                        return
                
                text = event.text or ""
                if not text.strip():
                    return
                
                parts = text.strip().split()
                cmd = parts[0].lower()
                
                # PING
                if cmd in ['.ping', '.p']:
                    await ping_handler(event, bot_num, system)
                
                # DELAY (OWNER ONLY)
                elif cmd in ['.dly', '.delay']:
                    await delay_handler(event, parts, system)
                
                # SANG MATA COMMANDS
                elif cmd in ['.sg', '.sangmata']:
                    await sangmata_handler(event, parts, client, bot_num, system)
                elif cmd in ['.sid', '.searchid']:
                    await search_id_handler(event, parts, client, bot_num, system)
                elif cmd in ['.cn', '.checkname']:
                    await check_name_handler(event, parts, client, bot_num, system)
                elif cmd in ['.cu', '.checkusername']:
                    await check_username_handler(event, parts, client, bot_num, system)
                elif cmd in ['.cb', '.checkbrain']:
                    await check_brain_handler(event, parts, client, bot_num, system)
                
                # RAID COMMANDS
                elif cmd in ['.rb', '.roastboy']:
                    await raid_handler(event, parts, client, bot_num, system, "boys_roast", "🔥 BOY RAID")
                elif cmd in ['.rg', '.roastgirl']:
                    await raid_handler(event, parts, client, bot_num, system, "girls_roast", "💖 GIRL RAID")
                elif cmd in ['.ra', '.abuse']:
                    await raid_handler(event, parts, client, bot_num, system, "abuse_raid", "💣 ABUSE RAID")
                elif cmd in ['.fg', '.flirt']:
                    await raid_handler(event, parts, client, bot_num, system, "flirt_lines", "💞 FLIRT RAID")
                
                # REPLY RAID COMMANDS
                elif cmd in ['.rr', '.replyraid']:
                    await replyraid_handler(event, parts, client, bot_num, system, "reply_raid", "🔄 REPLY RAID")
                elif cmd in ['.fr', '.flirtraid']:
                    await replyraid_handler(event, parts, client, bot_num, system, "flirt_reply", "💞 FLIRT RAID")
                elif cmd in ['.br', '.boyraid']:
                    await replyraid_handler(event, parts, client, bot_num, system, "boys_roast", "🔥 BOY RAID")
                elif cmd in ['.gr', '.girlraid']:
                    await replyraid_handler(event, parts, client, bot_num, system, "girls_roast", "💖 GIRL RAID")
                elif cmd in ['.ar', '.abuseraid']:
                    await replyraid_handler(event, parts, client, bot_num, system, "abuse_raid", "💣 ABUSE RAID")
                
                # ADMIN COMMANDS
                elif cmd in ['.addadmin', '.adda']:
                    await addadmin_handler(event, parts, client, bot_num, system)
                elif cmd in ['.remadmin', '.rema']:
                    await remadmin_handler(event, parts, client, bot_num, system)
                elif cmd in ['.block', '.blk']:
                    await block_handler(event, parts, client, bot_num, system)
                elif cmd in ['.unblock', '.unblk']:
                    await unblock_handler(event, parts, client, bot_num, system)
                elif cmd in ['.admins', '.adminlist']:
                    await admins_handler(event, system)
                
                # CONTROL COMMANDS
                elif cmd in ['.stop', '.st']:
                    await stop_handler(event, bot_num, system)
                elif cmd in ['.stats', '.stat']:
                    await stats_handler(event, system)
                elif cmd in ['.bots', '.botlist']:
                    await bots_handler(event, system)
                elif cmd in ['.help', '.h']:
                    await help_handler(event, system)
                
                # OTHER COMMANDS
                elif cmd in ['.r100', '.raid100']:
                    await r100_handler(event, parts, client, bot_num, system)
                elif cmd in ['.nuke', '.destroy']:
                    await nuke_handler(event, parts, client, bot_num, system)
                
                # STOP RAID COMMANDS
                elif cmd in ['.srr', '.stoprr']:
                    await stop_replyraid_handler(event, system)
                elif cmd in ['.sfr', '.stopfr']:
                    await stop_flirtraid_handler(event, system)
                elif cmd in ['.sbr', '.stopbr']:
                    await stop_boyraid_handler(event, system)
                elif cmd in ['.sgr', '.stopgr']:
                    await stop_girlraid_handler(event, system)
                elif cmd in ['.sar', '.stopar']:
                    await stop_abuseraid_handler(event, system)
            
            except Exception as e:
                # Suppress errors to keep terminal clean
                print(f"⚠️ Error in handler: {e}")
        
        # REPLY HANDLER FOR AUTO-REPLY RAIDS
        @client.on(events.NewMessage)
        async def ultra_reply(event):
            try:
                if not event.message or event.message.out:
                    return
                
                chat_id = event.chat_id
                sender_id = event.sender_id
                
                if system.is_blocked(sender_id):
                    return
                
                # Add to SangMata history on any message
                try:
                    user = await event.get_sender()
                    if user:
                        sangmata_bot.add_user_history(
                            user.id,
                            f"{user.first_name} {user.last_name if hasattr(user, 'last_name') else ''}".strip(),
                            user.username if hasattr(user, 'username') else None
                        )
                except:
                    pass
                
                # REPLY RAID
                if chat_id in system.reply_raids:
                    target_id = system.reply_raids[chat_id]
                    if sender_id == target_id:
                        if system.can_target_user(sender_id, target_id) or system.is_owner(sender_id):
                            try:
                                await event.react('🖕')
                            except:
                                pass
                            
                            messages = MESSAGE_DATABASE.get("reply_raid", ["**{emoji}**"])
                            if messages:
                                emoji = system.get_bot_emoji(bot_num)
                                msg = random.choice(messages).format(emoji=emoji)
                                try:
                                    await event.reply(msg)
                                except:
                                    pass
                
                # FLIRT RAID
                if chat_id in system.flirt_raids:
                    target_id = system.flirt_raids[chat_id]
                    if sender_id == target_id:
                        if system.can_target_user(sender_id, target_id) or system.is_owner(sender_id):
                            messages = MESSAGE_DATABASE.get("flirt_reply", ["**{emoji}**"])
                            if messages:
                                emoji = "💖" if bot_num % 2 == 0 else "😘"
                                msg = random.choice(messages).format(emoji=emoji)
                                try:
                                    await event.reply(msg)
                                except:
                                    pass
            
            except Exception as e:
                pass
        
        return client
        
    except Exception as e:
        print(f"❌ Bot {bot_num} failed: {str(e)[:50]}")
        return None

# ===================== HEALTHCHECK SERVER (RAILWAY) =====================
async def start_health_server():
    async def handle_client(reader, writer):
        try:
            await reader.read(1024)
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/plain\r\n"
                "Content-Length: 2\r\n"
                "Connection: close\r\n\r\n"
                "OK"
            )
            writer.write(response.encode())
            await writer.drain()
        except Exception:
            pass
        finally:
            writer.close()

    try:
        server = await asyncio.start_server(handle_client, "0.0.0.0", PORT)
        print(f"🌐 Healthcheck server listening on port {PORT}")
        return server
    except Exception as e:
        print(f"⚠️ Could not bind port {PORT}: {e}")
        return None

# ===================== MAIN FUNCTION =====================
async def main():
    os.makedirs("sessions", exist_ok=True)
    health_server = await start_health_server()
    
    print("=" * 60)
    print("⚡ ULTRA PERFECT BOT v8.2 - WITH SANG MATA")
    print("=" * 60)
    print(f"👑 Owner: {OWNER_ID}")
    print(f"👥 Admins: {len(load_admins())}")
    print(f"🤖 Bots: {len(BOT_TOKENS)}")
    print(f"⚡ Delay: {DELAY_SECONDS}s")
    print(f"🔥 Max Per Run: Unlimited")
    print("=" * 60)
    
    system = UltraPerfectBot()
    
    print("\n🚀 Starting ULTRA bots...\n")
    
    active_bots = []
    
    for i, token in enumerate(BOT_TOKENS, 1):
        if token.strip():
            try:
                bot = await create_ultra_bot(token, i, system)
                if bot:
                    active_bots.append(bot)
                    print(f"✅ Bot {i} - ULTRA READY")
                    await asyncio.sleep(2)  # Increased delay for stability
            except Exception as e:
                print(f"❌ Bot {i} failed: {str(e)[:50]}")
    
    print(f"\n🎯 ULTRA SYSTEM READY!")
    print(f"🤖 Active Bots: {len(active_bots)}")
    print(f"⚡ Delay: {DELAY_SECONDS}s")
    print(f"🔥 Max Per Run: Unlimited")
    print(f"🔍 SangMata: ENABLED")
    print(f"🔐 Access: ADMIN ONLY")
    print(f"👑 Owner: @TAKEKISSSSS")
    print(f"📢 Channel: @TAKEKISSS")
    print("\n" + "=" * 60)
    
    print("""
🔥 KEY FEATURES v8.2:
  • 🎯 CLICKABLE TAGS ONLY - No IDs in messages
  • 🔍 SANG MATA INTEGRATED - User history tracking
  • 👑 .dly COMMAND - Owner only can set delay
  • ⚡ IMPROVED STABILITY - Better error handling
  • 🔗 PROPER USER TAGS - All bots show correct tags

🔍 SANG MATA COMMANDS:
  • .sg @user - Check full history
  • .sid 123456 - Search by ID
  • .cn @user - Name history
  • .cu @user - Username history
  • .cb @user - Fun brain check

🎯 MESSAGE FORMAT:
  💎 @username
     🔥 Tere jaise ko middle finger...

  Tap on tag → Opens user profile
""")
    
    if active_bots:
        try:
            await asyncio.gather(*[bot.run_until_disconnected() for bot in active_bots])
        except KeyboardInterrupt:
            print("\n🛑 Stopping ULTRA bots...")
    else:
        print("\n❌ No bots started! Check token validity.")

# ===================== ENTRY POINT =====================
if __name__ == "__main__":
    try:
        print_start_animation()
        if sys.platform == "win32":
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"\n💀 FATAL ERROR: {e}")
        print("\nCheck if:")
        print("- Tokens are valid")
        print("- Internet connection is working")
        print("- Telethon is installed: pip install telethon")