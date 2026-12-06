
init python:
    show_image_move_hidden = True

    if "image_move_hidden" not in config.overlay_screens:
        config.overlay_screens.append("image_move_hidden")


label main_menu:
    call screen main_menu
    return


label start:

    if start_search_menu:
        $ show_image_move_hidden = False
        scene ingame_background
        call screen search_projects_menu

    if start_image_pos_tool:
        $ show_image_move_hidden = True
        scene ingame_background

    # Here begins your game script.

    "line 1"
    "line 2"
    "line 3"
    "line 4"
    "line 5"
    "line 6"
    "line 7"
    "line 8"
    "line 9"
    "line 10"

    return

