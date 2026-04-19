# Here's the code for the phone!

define nvl_mode = "phone"  ##Allow the NVL mode to become a phone conversation
define MC_Name = "Apollozaza" ##The name of the main character, used to place them on the screen
define S = "Mr.Anatha"

init -1 python:
    phone_position_x = 0.5
    phone_position_y = 0.5

    def Phone_ReceiveSound(event, interact=True, **kwargs):
        if event == "show_done":
            renpy.sound.play("audio/ReceiveText.ogg")
    def Phone_SendSound(event, interact=True, **kwargs):
        if event == "show_done":
            renpy.sound.play("audio/SendText.ogg")
    def print_bonjour():
        print("bonjour")


transform phone_transform(pXalign=0.5, pYalign=0.5):
    xcenter pXalign
    yalign pYalign

transform phone_appear(pXalign=0.5, pYalign=0.5): #Used only when the dialogue have one element
    xcenter pXalign
    yalign pYalign

    on show:
        yoffset 1080
        easein_back 1.0 yoffset 0

    
transform message_appear(pDirection):
    alpha 0.0
    xoffset 50 * pDirection
    parallel:
        ease 0.5 alpha 1.0
    parallel:
        easein_back 0.5 xoffset 0

transform message_appear_icon():
    zoom 0.0
    easein_back 0.5 zoom 1.0
    

transform message_narrator:
    alpha 0.0
    yoffset -50

    parallel:
        ease 0.5 alpha 1.0
    parallel:
        easein_back 0.5 yoffset 0

## ------------------------------------------------------------------------------------ ##

default notification_visible = False
default notification_title = ""
default notification_icon = "📅"
default notification_text = ""

transform notification_slide_in:
    yoffset -50
    alpha 0.0
    parallel:
        ease 0.6 yoffset 0
    parallel:
        ease 0.4 alpha 1.0

transform notification_slide_out:
    yoffset 0
    alpha 1.0
    parallel:
        ease 0.4 yoffset -150
    parallel:
        ease 0.3 alpha 0.0

screen PhoneDialogue(dialogue, items=None):

    style_prefix "phoneFrame"
    frame at phone_transform(phone_position_x, phone_position_y):
        if len(dialogue) == 1:
            at phone_appear(phone_position_x, phone_position_y)
        viewport:
            draggable True
            mousewheel True
            yinitial 1.0
            vbox:
                null height 20
                use nvl_phonetext(dialogue)
                null height 100

    if notification_visible:
        frame:
            xalign 0.5
            yalign 0.38
            xsize 230
            ysize 80
            background Transform("notification_bg_lg.png", size=(230, 80))
            padding (14, 10)
            at notification_slide_in
            vbox:
                spacing 4
                hbox:
                    spacing 6
                    text notification_icon:
                        size 12
                    text notification_title:
                        size 12
                        color "#888888"
                        bold True
                text notification_text:
                    size 15
                    color "#000000"


screen nvl_phonetext(dialogue):
    style_prefix None

    $ previous_d_who = None
    for id_d, d in enumerate(dialogue):
        if d.who == None: # Narrator
            text d.what:
                    xpos -200
                    ypos 0.0
                    xsize 360
                    text_align 0.5
                    italic True
                    size 28
                    slow_cps False
                    id d.what_id
                    if d.current:
                        at message_narrator
        else:
            if d.who == MC_Name:
                $ message_frame = "phone_send_frame.png"
            else:
                $ message_frame = "phone_received_frame.png"

            hbox:
                spacing 10
                if d.who == MC_Name:
                    box_reverse True
                
                #If this is the first message of the character, show an icon
                if previous_d_who != d.who:
                    if d.who == MC_Name:
                        $ message_icon = "phone_send_icon.png"
                    elif d.who == S:
                        $ message_icon = "phone_s_icon.png"
                    else:
                        $ message_icon = "phone_received_icon.png"

                    add message_icon:
                        if d.current:
                            at message_appear_icon()
                        
                else:
                    null width 107

                vbox:
                    yalign 1.0
                    if d.who != MC_Name and previous_d_who != d.who:
                        text d.who

                    frame:
                        padding (20,20)
                        
                        background Frame(message_frame, 23,23,23,23)
                        xsize 360

                        if d.current:
                            if d.who == MC_Name:
                                at message_appear(1)
                            else:
                                at message_appear(-1)

                        text d.what:
                            pos (0,0)
                            xsize 340
                            slow_cps False
                            

                            if d.who == MC_Name :
                                color "#FFF"
                                text_align 1.0
                                xpos -460
                            else:
                                color "#000"

                                
                            id d.what_id
        $ previous_d_who = d.who
                    
style phoneFrame is default

style phoneFrame_frame:
    background Transform("phone_background.png", xcenter=0.5,yalign=0.5)
    foreground Transform("phone_foreground.png", xcenter=0.5,yalign=0.5)
    
    ysize 580
    xsize 346

style phoneFrame_viewport:
    yfill True
    xfill True

    yoffset -20

style phoneFrame_vbox:
    spacing 10
    xfill True

screen PhoneIdle():
    add Transform("phone_background.png", xcenter=0.5, yalign=0.5, zoom=0.65) at phone_transform(phone_position_x, phone_position_y)
    
    # notification อยู่ระหว่าง background กับ foreground
    if notification_visible:
        frame:
            xalign 0.5
            yalign 0.38
            xsize 260
            background Frame("#FFFFFFEE", 20, 20, 20, 20)
            padding (14, 10)
            at notification_slide_in
            vbox:
                spacing 4
                hbox:
                    spacing 6
                    text notification_icon:
                        size 12
                    text notification_title:
                        size 12
                        color "#888888"
                        bold True
                text notification_text:
                    size 15
                    color "#000000"

    # foreground วางทับทีหลัง ทำให้ notification อยู่ใต้กรอบ
    add Transform("phone_foreground.png", xcenter=0.5, yalign=0.5, zoom=0.65) at phone_transform(phone_position_x, phone_position_y)