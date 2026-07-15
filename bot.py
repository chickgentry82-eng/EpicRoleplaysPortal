import discord
from discord.ext import tasks
import requests
import os

from dotenv import load_dotenv


load_dotenv()


TOKEN = os.getenv("DISCORD_TOKEN")

GUILD_ID = int(
    os.getenv("GUILD_ID")
)

STAFF_ROLE_ID = int(
    os.getenv("STAFF_ROLE_ID")
)


WEBSITE_URL = (
    "http://127.0.0.1:5000/api/staff-sync"
)



intents = discord.Intents.default()

intents.members = True

intents.presences = True

intents.message_content = True



client = discord.Client(
    intents=intents
)



async def send_staff_update():

    guild = client.get_guild(
        GUILD_ID
    )


    if not guild:

        print("Server not found")

        return



    role = guild.get_role(
        STAFF_ROLE_ID
    )


    if not role:

        print("Staff role not found")

        return



    staff = []


    for member in role.members:


        if member.bot:
            continue



        highest_role = "Member"


        roles = [
            r for r in member.roles
            if r.name != "@everyone"
        ]


        if roles:

            highest_role = roles[-1].name



        staff.append({

            "discord_id": str(member.id),

            "username": member.name,

            "avatar": str(
                member.display_avatar.url
            ),

            "role": highest_role,

            "online":
                member.status != discord.Status.offline

        })



    try:

        response = requests.post(

            WEBSITE_URL,

            json={
                "staff": staff
            },

            timeout=5

        )


        print(
            "Staff synced:",
            len(staff),
            response.status_code
        )


    except Exception as e:

        print(
            "Website sync failed:",
            e
        )



@tasks.loop(seconds=5)
async def sync_staff():

    await send_staff_update()



@client.event
async def on_ready():

    print(
        f"Logged in as {client.user}"
    )


    await send_staff_update()


    if not sync_staff.is_running():

        sync_staff.start()



client.run(
    TOKEN
)