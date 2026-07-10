from PIL import Image, ImageDraw

CELL_SIZE = 15          
CELL_GAP = 2            
PADDING = 20           

COLORS = {
    0: "#ebedf0",   
    1: "#9be9a8",   
    2: "#40c463",   
    3: "#30a14e",   
    4: "#216e39"    
}


def get_color(count):
    """Return the color based on contribution count."""

    if count == 0:
        return COLORS[0]
    elif count <= 3:
        return COLORS[1]
    elif count <= 6:
        return COLORS[2]
    elif count <= 9:
        return COLORS[3]
    else:
        return COLORS[4]


def draw_chart(weeks):

    total_weeks = len(weeks)

    width = (total_weeks * (CELL_SIZE + CELL_GAP)) + (2 * PADDING)
    height = (7 * (CELL_SIZE + CELL_GAP)) + (2 * PADDING)

    image = Image.new(
        "RGB",
        (width, height),
        "white"
    )

    draw = ImageDraw.Draw(image)

    for week_index, week in enumerate(weeks):

        days = week["contributionDays"]

        for day_index, day in enumerate(days):

            count = day["contributionCount"]

            color = get_color(count)

            x1 = PADDING + week_index * (CELL_SIZE + CELL_GAP)
            y1 = PADDING + day_index * (CELL_SIZE + CELL_GAP)

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            draw.rectangle(
                [(x1, y1), (x2, y2)],
                fill=color
            )

    output_file = "github_contributions.png"

    image.save(output_file)

    return output_file