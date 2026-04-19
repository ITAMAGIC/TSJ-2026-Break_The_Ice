init python:
    import math
    def rainbow_char(char, offset):
        # คำนวณสีรุ้งตาม time + offset
        r = int((math.sin(renpy.get_game_runtime() * 3 + offset * 0.5) + 1) * 127)
        g = int((math.sin(renpy.get_game_runtime() * 3 + offset * 0.5 + 2) + 1) * 127)
        b = int((math.sin(renpy.get_game_runtime() * 3 + offset * 0.5 + 4) + 1) * 127)
        return "#{:02x}{:02x}{:02x}".format(r, g, b)

screen rainbow_text(text_str):
    hbox:
        for i, char in enumerate(text_str):
            $ col = rainbow_char(char, i)
            text char:
                color col
                size 30