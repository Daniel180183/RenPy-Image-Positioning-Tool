
init offset = 100

define config.name = "RenPy Image Positioning Tool"

init python:
    build.directory_name = "RenPy_Image_Positioning_Tool_V[project_version]"
    build.executable_name = "RenPy_Image_Positioning_Tool_V[project_version]"

    build.include_update = False

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    build.documentation('*.html')
    build.documentation('*.txt')
