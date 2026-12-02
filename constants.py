# for bot
ANGLER = 1504819900957589555
FRIEDFISH = '<:friedfish:1561070704844341410>'
HAIKU = '<:haiku:1575480419368042578>'
HELLOS = [
    'Welcome.',
    'Hello!',
    'Greetings.',
    '...and how may I help you this fine new loop?'
]
HELLO_WEIGHTS = [
     3,
     2,
     2,
     0.1
]
COINS = ['<:heads:1575480490482466917>','<:tails:1575480474737057822>']
GUILD = 1504795388417150976     # This variable is for testing! It syncs commands faster to my own server
FUN = [
    "How's life?",
    "Hmm, someone in this conversation needs to sleep.",
    "Anyone care to brief the silly butterfly on our current situation?",
    "Ah! Words!",
    "Fine day to you all.",
    "Has the fish committed any assault today?",
    "Who are we blaming for our problems today..."
]

THANKS = ["ty storyteller", "thanks storyteller", "thanks bot", "ty bot", "thanks", "ty"]
YOURE_WELCOME = ["You are very welcome!", "Thank *you* for the brilliant poem.", ":D"]

STOOOP = ['bot stop', 'bot shut', 'storteller stop', 'storteller shut', 'bot no']
OUCH = ['Hey!', 'Ouch.', 'That was mean.', 'Hmm. I think not.', 'You first!']

INTRO = ["who are you bot", "who are you storyteller", "what's the bot for", "whats the bot for", "what is the bot for", "hello storyteller", "!intro", "!about"]
temp = ["Hello! I am the Singer-Storyteller, but you can just call me Storyteller. Or Haiku, if you would like an in-joke!\n",
        "I prefer he/him, but I *am* a discord bot, so feel free to use it/its as well. The Sparrow made me to die, but I live on in their computer. Ha!\n",
        "As a bot, I look around the server for haikus and chat sometimes! There's also this one fish... \n",
        "-# Use `!help` to find out more."]
STORY_INTRO = "".join(temp)

TABLE = 'screw_it'

# for tools
c = {
    "in ": [2.54, "centimetres"], #cm
    "ft ": [0.3048, "metres"], #m
    "yd ": [0.9144, "metres"], #m
    "mi ": [1.6093, "kilometres"], #km
    "fl oz ": [28.41, "mililitres"], #mL
    "pt ": [0.568, "litres"], #L
    "gal ": [4.546, "liters"], #L
    "oz ": [28.35, "grams"], #g
    "lb ": [0.4536, "kilograms"], #kg
    "st ": [6.3503, "kilograms"] #kg
}
c_full = {
    "inch": [2.54, "centimetres"], #cm
    "feet": [0.3048, "metres"], #m - unfortunatley, english
    "yard": [0.9144, "metres"], #m
    "mile": [1.6093, "kilometres"], #km
    "fluid ounce": [28.41, "mililitres"], #mL
    "pint": [0.568, "litres"], #L
    "gallon": [4.546, "liters"], #L
    "ounce": [28.35, "grams"], #g
    "pound": [0.4536, "kilograms"], #kg
    "stone": [6.3503, "kilograms"] #kg
}
c_all = [c, c_full]
SYLLABLES_OVERRIDE = {
    'couldnt': 2,
    'placeholder': 3,
}

# other stuff
def give_msg_back(user):
    options = [f"Now, now. Give {user} their message back.",
               f"Not the time to be mean and kidnap {user}'s message, dear.",
               f"Oh no, did you really copy and delete a message from {user}? That's not very nice, is it?"]
    return options
