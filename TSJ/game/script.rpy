define MC = Character("You")
define e = Character("Eileen")
define boss = Character("???")
define NPC = Character("Colleague")

define MC_nvl = Character("Apollozaza", kind=nvl, callback=Phone_SendSound)
define S_nvl = Character("Mr.Anatha", kind=nvl, callback=Phone_ReceiveSound)

define config.adv_nvl_transition = None
define config.nvl_adv_transition = Dissolve(0.3)

image street_day = "street_day.jpg"
image street_beach = "street_beach.jpg"
image hold_hands = "temp_holdHand.jpg"
image beach_night = "beach_night.jpg"
image black_screen = "black_screen.png"
image cafe_stance = "cafeteria_stance.jpg"
image cafe_bg = "cafeteria_bg.jpg"
image train = "train_view.jpg"

label start:

    "The storyline within this game is entirely fictional. Names, characters, places, and incidents are either products of the author's imagination. Any resemblance to actual events, locales, or persons, living or dead, is purely coincidental."
    scene beach_night:
        fit "cover"
    show hold_hands at center:
        fit "contain"
    with fade
    pause 1.0
    
    "{cps=50}So...{/cps}{w=.5} Do you want to be my boyfriend? {w=.5}I really like you{w=.5}, you know..."

    "{cps=20}What...?{w=.5} Did you just...{w=.5} ask me out...?{/cps} {w=.5}I- I..."

    scene black_screen:
        fit "cover"
    with fade
    pause 0.5

    "{cps=35}This is my story before i became a luckiest guy in the world.{/cps}"

    NPC "{cps=20}*Whisper* Hey{w=.5}, This is almost lunch time now{w=.5}, where are we eating today?{/cps}"

    MC ".{w=.8}.{w=.8}.{w=.8}"

    NPC "hey.{w=.6} hey!{w=.8}{nw}"
    
    extend " HEY!" with vpunch

    MC "Uh! yes??, sorry{w=.5}, I was just...{w=.5} {cps=20}thinking about something.{/cps}"

    NPC "{cps=10}I asked you where we are eating today{/cps}{w=.5}{nw}"
    extend "{cps=30}, did you work so hard you went deaf??{/cps}" with vpunch

    MC "{cps=10}Uhh...{/cps} {cps=30}No{/cps}, {cps=30}Well{/cps}{cps=10}...{/cps}{w=.5}{cps=30}, could be that{/cps}"

    "{cps=20}I just wanna go home...{/cps}"

    NPC "Don't over do it.{w=.5} You know{w=.5}, gotta take care of yourself{w=.5}, alright?"

    NPC "{cps=20}Fighting with this sucking-capitalist world is not so easy{w=.5}, so keep your head up, and work hard{w=.5}, okay?{/cps}"

    NPC "{cps=20}Then{w=.5}, i recommend you to get lunch at the cafeteria today, is that alright?{/cps}"

    MC "{cps=20}Yeah{w=.3}, sure{w=.2}, Thank a lot.{w=.4} Let us go then.{/cps}"

    "{cps=15}sucking-capitalist world...{/cps}{w=.5}{cps=30}, huh?{/cps}"

    scene cafe_bg:
        fit "cover"
    show cafe_stance at center:
        fit "contain"
    with fade
    pause 0.5

    "Ding!!" with vpunch

    show screen PhoneIdle
    $ notification_icon = "📅"
    $ notification_title = "Calendar"
    $ notification_text = "Srankong vacation starts from tomorrow"
    $ notification_visible = True
    pause
    $ notification_visible = False
    hide screen PhoneIdle

    NPC "{cps=20}Tomorrow is the first day of the Srankong???{/cps}{w=.5}{cps=13}, almost forgot...{/cps}"

    MC "{cps=20}Ah{w=.5}, you're right.{w=.5} Do you have any plan this vacation?{/cps}"

    MC "{cps=25}I have to go back Yaso{cps=10}...{/cps}{w=.5}, Heard the siblings need workers{/cps}"

    NPC "{cps=10}Uhm...{/cps}{w=.5}{cps=20}Yaso?{/cps}{w=.5}, I was planning to go there as well"

    NPC "Heard the sea there is {gradient2=3-#ff0000-#ff7700-3-#00ff00-#0000ff-3-#ff00ff-#ff0000-3}majestic{/gradient2}"

    NPC "{cps=25}You're so lucky~{/cps}{w=.5}, to have a house at seaside"

    MC "Haha{w=.5}, not that much"

    NPC "Hm?{w=.5} is it already this late?{w=.5} Have to take care of my work's plan{w=.5}, I'll take my leave then"

    NPC "Oh!{w=.5}{cps=25}, and don't forget to send me your meeting reports this evening{/cps}, ok?{w=.5}, good luck"

    "{cps=25}So clearing my desk today...{/cps} *sigh*"

    scene train:
        fit "cover"
    with fade
    pause 1

    

## ---------------------------------------------------------------------------------------------------------------------------- ##

    $ player_name = renpy.input("What is my name..?")
    $ player_name = player_name.strip()

    if player_name =="":
        $ player_name = "MC"

    player_name ""

label day1:

label day2:

label day3:

label day4:

label day5:

    jump end

label end:
    return

screen input_name:
    frame:
        xalign 0.5
        yalign 0.5
        ypadding 50
        xpadding 100
        has vbox

        text "What is my name..?"
        input default "MC" value VariableInput("player_name")

        frame:
            top_margin 50
            xpadding 20
            ypadding 10
            textbutton "done" action Return(value="player_name")

    