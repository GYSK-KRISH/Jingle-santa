import os
import random
import re
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler


load_dotenv()
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

ID=["U0A8AA05GMC"]
GREETING_WORDS = ["hi", "hello" , "elloooo","hii","elloo","elloooo","ellooo","hello","hey"]
CHRISTMAS_WORDS = ["christmas","merry christmas","happy christmas"]
CHRISTMAS_REACTION =[ "evergreen_tree","christmassy","christmas-cat","christmasparrot" , "advent-hat" , "advent-mint","advent-tree","advent-snowman","advent-cookie","advent-bow","advent-gift"]
DM_WORD = ["dm" , "dmm" , "DM", "DM ME" , "Dm" ]
DM_REACTION = ["typingcat" , "typingresponse"]


def add_random_reaction(channel, ts, reaction_list):
    
    emoji = random.choice(reaction_list)

    app.client.reactions_add(
        channel=channel,
        timestamp=ts,
        name=emoji
    )

@app.event("message")
def on_message(event , say):

    if event.get("bot_id") or event.get("subtype"):
        return

    text = event.get("text", "")
    clean_text = re.sub(r"[^\w\s]", " ", text.lower()).strip()
    thread = event.get("thread_ts") or event.get("ts")
    user = event.get("user")

    #MENTION 
    for uid in ID:
        if f"<@{uid}>" in text:
            say(
                text=f"HEY <@{uid}> THANK YOU :cat-heart: FOR PINING ME I WILL BEE BACK SOON :christmas-cat:",
                thread_ts=thread
            )

            app.client.reactions_add(
                channel=event.get("channel"),
                timestamp=event.get("ts"),
                name="advent-snowman"
            )
            return

    #GREETING
    if clean_text in GREETING_WORDS:
        say(
            text=f":cat-heart: HI :hie: <@{user}> :neurocheer: WELCOME TO THE CHANNEL!!!!!!! ",
            thread_ts=thread
        )
        return

    #CHRISTMAS 
    if clean_text in CHRISTMAS_WORDS:
        say(
            text=F":advent-gift: Hello <@{user}> MERRY CHRISTMAS TO YOU TOO :christmas: ",
            thread_ts=thread
        )
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in CHRISTMAS_WORDS ):
            add_random_reaction(
                event.get("channel"), 
                event.get("ts"), 
                CHRISTMAS_REACTION)


    #DM 
    if clean_text in DM_WORD:
        say(
            text=f"WAIT <@{user}> I WILL DM YOU ",
            thread_ts=thread
        )
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            DM_REACTION
        )
        app.client.chat_postMessage(
            channel=user,
            text="YOU CAN DM ME NOW :cat-heart:  WEBSITE LINK : https://jingle-santa.gysk-krish.hackclub.app   "
        )



#WELCOME
@app.event("member_joined_channel")
def welcome_message(event, say):

    user = event.get("user")
    channel = event.get("channel")

    if not user or not channel:
        return

    say (
        text =(f":yayayayayay:  SOMEONE JOIN US <@{user}> :yayayayayay: " ),
            channel=channel
    )


#LEAVE
@app.event("member_left_channel")
def welcome_message(event, say):

    user = event.get("user")
    channel = event.get("channel")

    if user or channel:
        return

    say (
        text =(f":sadcry: SOMEONE LEFT US <@{user}> :sadcry: " ),
            channel=channel
    )


if __name__ == "__main__":
    print("WORKING")
    SocketModeHandler(app , os.environ.get("SLACK_APP_TOKEN")).start()