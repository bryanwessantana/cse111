                                # - SCENE/DRAW 2D - #

# - W03 & W04 Activity - #

# Import the functions from the Draw 2-D library
# so that they can be used in this program.
from draw2d import \
    start_drawing, draw_line, draw_oval, draw_arc, \
    draw_rectangle, draw_polygon, draw_text, finish_drawing

def main(): # Working
    scene_width = 800
    scene_height = 500

    # Call the start_drawing function in the draw2d.py
    # library which will open a window and create a canvas.
    canvas = start_drawing("Scene",
            scene_width, scene_height)

    # Call your drawing functions such
    # as draw_sky and draw_ground here.

    draw_sky(canvas, scene_width, scene_height)
    draw_ground(canvas, scene_width, scene_height)

    # Call the finish_drawing function
    # in the draw2d.py library.
    finish_drawing(canvas)

# Define your functions such as
# draw_sky and draw_ground here.

def draw_sky(canvas, scene_width, scene_height): # Working
    """Draw the sky and all the objects in the sky."""
    draw_rectangle(canvas, 0, scene_height / 3,
        scene_width, scene_height, width=0, fill="steelBlue1")

    # Draw the cloud.
    cloud_center_x = 170
    cloud_bottom = 330
    cloud_height = 300
    draw_cloud(canvas, cloud_center_x, 
        cloud_bottom, cloud_height)

    # Draw the cloud.
    cloud_center_x = 600
    cloud_bottom = 385
    cloud_height = 350
    draw_cloud(canvas, cloud_center_x, 
        cloud_bottom, cloud_height)

    # Draw the cloud.
    cloud_center_x = 590
    cloud_bottom = 350
    cloud_height = 500
    draw_cloud(canvas, cloud_center_x, 
        cloud_bottom, cloud_height)

    # Draw the sun.
    sun_center_x = 0
    sun_bottom = 400
    sun_height = 700
    draw_sun(canvas, sun_center_x,
    sun_bottom, sun_height)

def draw_sun(canvas, center_x, bottom, height): # Working
    
    sun_width = height / 4
    sun_height = height / 4
    sun_left = center_x - sun_width / 2
    sun_right = center_x + sun_width / 2
    sun_top = bottom + sun_height

    # Draw the format of the sun.
    draw_oval(canvas, 
        sun_left, sun_top, sun_right, bottom, 
        outline="white", width=1, fill="yellow")

    sun_width = height / 6
    sun_height = height / 6
    sun_left = center_x - sun_width / 2
    sun_right = center_x + sun_width / 2
    sun_top = bottom + sun_height

def draw_cloud(canvas, center_x, bottom, height): # Working

    cloud_width = height / 2
    cloud_height = height / 8
    cloud_left = center_x - cloud_width / 2
    cloud_right = center_x + cloud_width / 2
    cloud_top = bottom + cloud_height

    # Draw the format of the clouds.
    draw_oval(canvas, 
        cloud_left, cloud_top, cloud_right, bottom, 
        outline="white", width=1, fill="white")

    cloud_width = height / 6
    cloud_height = height / 10
    cloud_left = center_x - cloud_width / 2
    cloud_right = center_x + cloud_width / 2
    cloud_top = bottom + cloud_height

def draw_ground(canvas, scene_width, scene_height): # Working
    """Draw the ground and all the objects on the ground."""
    draw_rectangle(canvas, 0, 0,
        scene_width, scene_height / 3, width=0, fill="dark green")

    # Draw the first pine tree.
    tree_center_x = 170
    tree_bottom = 100
    tree_height = 200
    draw_pine_tree(canvas, tree_center_x,
            tree_bottom, tree_height)
    
    # Draw the second pine tree.
    tree_center_x = 90
    tree_bottom = 70
    tree_height = 220
    draw_pine_tree(canvas, tree_center_x,
            tree_bottom, tree_height)

    # Draw the third pine tree.
    tree_center_x = 600
    tree_bottom = 90
    tree_height = 200
    draw_pine_tree(canvas, tree_center_x,
            tree_bottom, tree_height)

    # Draw the fourth pine tree.
    tree_center_x = 730
    tree_bottom = 70
    tree_height = 190
    draw_pine_tree(canvas, tree_center_x,
            tree_bottom, tree_height)

    # Draw the house
    house_center_x = 1000
    house_bottom = 380
    house_height = 150
    draw_house(canvas, house_center_x,
            house_bottom, house_height)

def draw_pine_tree(canvas, center_x, bottom, height): # Working

    trunk_width = height / 10
    trunk_height = height / 8
    trunk_left = center_x - trunk_width / 2
    trunk_right = center_x + trunk_width / 2
    trunk_top = bottom + trunk_height

    # Draw the trunk of the pine tree.
    draw_rectangle(canvas,
        trunk_left, trunk_top, trunk_right, bottom,
        outline="gray20", width=1, fill="saddleBrown")

    skirt_width = height / 2
    skirt_height = height - trunk_height
    skirt_left = center_x - skirt_width / 2
    skirt_right = center_x + skirt_width / 2
    skirt_top = bottom + height

    # Draw the crown (also called skirt) of the pine tree.
    draw_polygon(canvas, center_x, skirt_top,
            skirt_right, trunk_top,
            skirt_left, trunk_top,
            outline="gray20", width=1, fill="forestGreen")

def draw_house(canvas, height, center_x, bottom): # Working

    house_width = height / 8.5
    house_height = height / 3.9
    house_left = center_x - house_width / 1
    house_right = center_x + house_width / 1
    house_top = bottom + house_height / 2

    draw_rectangle(canvas,
        house_left, house_top, house_right, bottom,
        outline="paleGoldenrod", width=1, fill="paleGoldenrod")
    
    roof_width = height / 3
    roof_height = height - house_height
    roof_left = center_x - roof_width / 2
    roof_right = center_x + roof_width / 2
    roof_top = bottom + house_height

    draw_polygon(canvas, center_x, roof_top,
            roof_right, house_top,
            roof_left, house_top,
            outline="black", width=1, fill="brown2")

    door_width = height / 2
    door_height = house_height / 2
    door_left = center_x - house_width / 6
    door_right = center_x + house_width / 6
    door_top = bottom + house_height / 4

    draw_rectangle(canvas,
        door_left, door_top, door_right, bottom,
        outline="black", width=1, fill="tan4")

# Call the main function so that
# this program will start executing.
main() # Working