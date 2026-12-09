"""Render one checked Structurizr view as a PNG using a separate visual layout."""
from argparse import ArgumentParser
from math import hypot
import json
import textwrap

from compare_files import local_file

KINDS = {
    "people": ("Person", "#dcebf7"), "softwareSystems": ("Software system", "#def2e9"),
    "containers": ("Container", "#def2e9"), "components": ("Component", "#def2e9"),
}
NODE_WIDTH = 250
NODE_HEIGHT = 105


def selected_view(workspace, key):
    elements, relationships, children = {}, {}, {}

    def add(model):
        for kind, (caption, fill) in KINDS.items():
            for item in model.get(kind, []):
                elements[item["id"]] = (item["name"], item.get("technology") or caption, fill)
                children[item["id"]] = {child["id"] for child in item.get("containers", [])}
                relationships.update((rel["id"], rel) for rel in item.get("relationships", []))
                add(item)

    add(workspace["model"])
    matches = [
        view for kind in ("systemContextViews", "systemLandscapeViews", "containerViews")
        for view in workspace["views"].get(kind, []) if view["key"] == key
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected one static context, landscape or container view named {key}.")
    view = matches[0]
    visible = {record["id"]: elements[record["id"]] for record in view.get("elements", [])}
    edges = {record["id"]: relationships[record["id"]] for record in view.get("relationships", [])}
    system_id = view.get("softwareSystemId")
    internal_ids = children.get(system_id, set()) & visible.keys()
    system = (elements[system_id][0], internal_ids) if internal_ids else None
    return visible, edges, system


def validate_layout(layout, visible, edges):
    if set(layout["nodes"]) != set(visible) or set(layout["edges"]) != set(edges):
        raise ValueError("Layout must match exactly the element and relationship IDs in the selected view.")
    width, height = layout["size"]
    if not all(isinstance(value, int) and 400 <= value <= 4000 for value in (width, height)):
        raise ValueError("The canvas dimensions must be integers between 400 and 4000 pixels.")
    coordinates = list(layout["nodes"].values())
    for line in layout["edges"].values():
        coordinates.extend([line["label"], *line.get("via", [])])
    for x, y in coordinates:
        if not (isinstance(x, int) and isinstance(y, int) and 0 <= x < width and 0 <= y < height):
            raise ValueError("Every layout coordinate must be an integer inside the canvas.")
    for x, y in layout["nodes"].values():
        if not (NODE_WIDTH / 2 <= x <= width - NODE_WIDTH / 2
                and 80 + NODE_HEIGHT / 2 <= y <= height - NODE_HEIGHT / 2):
            raise ValueError("An element box would be clipped or overlap the title area.")
    return width, height


def boundary(center, toward):
    x, y = center
    dx, dy = toward[0] - x, toward[1] - y
    scale = max(abs(dx) / (NODE_WIDTH / 2), abs(dy) / (NODE_HEIGHT / 2))
    if not scale:
        raise ValueError("A relationship needs distinct effective endpoints or a waypoint.")
    return x + dx / scale, y + dy / scale


def draw_arrow(draw, points):
    stroke = "#456581"
    draw.line(points, fill=stroke, width=3, joint="curve")
    (sx, sy), (x, y) = points[-2:]
    dx, dy = x - sx, y - sy
    length = hypot(dx, dy)
    if not length:
        raise ValueError("A relationship needs a final segment of nonzero length.")
    ux, uy = dx / length, dy / length
    draw.polygon([(x, y), (x - 13 * ux + 6 * uy, y - 13 * uy - 6 * ux),
                  (x - 13 * ux - 6 * uy, y - 13 * uy + 6 * ux)], fill=stroke)


def label(draw, limits, text, point, font, max_chars, fill, background=None):
    wrapped = "\n".join(textwrap.wrap(text, max_chars, break_long_words=False))
    left, top, right, bottom = draw.multiline_textbbox((0, 0), wrapped, font=font, spacing=4)
    x, y = point
    bounds = (x - (right - left) / 2, y - (bottom - top) / 2,
              x + (right - left) / 2, y + (bottom - top) / 2)
    if bounds[0] < limits[0] or bounds[1] < limits[1] or bounds[2] > limits[2] or bounds[3] > limits[3]:
        raise ValueError(f"Label exceeds its drawing area: {text}")
    if background:
        draw.rectangle((bounds[0] - 4, bounds[1] - 3, bounds[2] + 4, bounds[3] + 3), fill=background)
    draw.multiline_text((bounds[0] - left, bounds[1] - top), wrapped, font=font,
                        fill=fill, align="center", spacing=4)
    return bounds


def render(workspace, layout, output, font_path):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as error:
        raise ValueError("Install Pillow 10.1 or later in the workshop environment.") from error
    visible, edges, system = selected_view(workspace, layout["view"])
    width, height = validate_layout(layout, visible, edges)
    page = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(page)

    def font(size):
        return ImageFont.truetype(font_path, size) if font_path else ImageFont.load_default(size=size)

    limits = (10, 10, width - 10, height - 10)
    ink = "#16344d"
    label(draw, (10, 5, width - 10, 75), layout["title"], (width / 2, 35), font(30), 70, ink)
    if system:
        name, internal_ids = system
        inside = [layout["nodes"][key] for key in internal_ids]
        left = min(x for x, _ in inside) - NODE_WIDTH / 2 - 25
        right = max(x for x, _ in inside) + NODE_WIDTH / 2 + 25
        top = min(y for _, y in inside) - NODE_HEIGHT / 2 - 55
        bottom = max(y for _, y in inside) + NODE_HEIGHT / 2 + 25
        if not (10 <= left < right <= width - 10 and 80 <= top < bottom <= height - 10):
            raise ValueError(f"System boundary needs more space around its elements: {name}")
        frame = (left, top, right, bottom)
        for key in visible.keys() - internal_ids:
            x, y = layout["nodes"][key]
            if overlap(frame, (x - NODE_WIDTH / 2, y - NODE_HEIGHT / 2,
                               x + NODE_WIDTH / 2, y + NODE_HEIGHT / 2)):
                raise ValueError(f"System boundary intersects an external element: {visible[key][0]}")
        draw.rounded_rectangle(frame, radius=14, outline="#7796a7", fill="#f3f8fa", width=2)
        label(draw, (left + 6, top + 5, right - 6, top + 44), name,
              ((left + right) / 2, top + 23), font(17), 27, ink)
    for identifier, relation in edges.items():
        source = layout["nodes"][relation["sourceId"]]
        destination = layout["nodes"][relation["destinationId"]]
        via = layout["edges"][identifier].get("via", [])
        start = boundary(source, via[0] if via else destination)
        end = boundary(destination, via[-1] if via else source)
        draw_arrow(draw, [start, *via, end])

    obstacles = []
    for identifier, (name, kind, color) in visible.items():
        x, y = layout["nodes"][identifier]
        box = (x - NODE_WIDTH / 2, y - NODE_HEIGHT / 2, x + NODE_WIDTH / 2, y + NODE_HEIGHT / 2)
        if any(overlap(box, other) for other in obstacles):
            raise ValueError(f"Element boxes overlap near {name}.")
        obstacles.append(box)
        draw.rounded_rectangle(box, radius=12, fill=color, outline="#456581", width=2)
        label(draw, (box[0] + 8, box[1] + 6, box[2] - 8, y + 16), name,
              (x, y - 13), font(20), 22, ink)
        label(draw, (box[0] + 8, y + 17, box[2] - 8, box[3] - 4), kind,
              (x, y + 32), font(15), 26, ink)

    for identifier, relation in edges.items():
        text = relation.get("description") or identifier
        pos = layout["edges"][identifier]["label"]
        bounds = label(draw, limits, text, pos, font(17), 27, ink, "white")
        if any(overlap(bounds, other) for other in obstacles):
            raise ValueError(f"A relationship label overlaps another item: {text}")
        obstacles.append(bounds)

    with output.open("xb") as handle:
        page.save(handle, format="PNG")
    print(f"{layout['view']}: {len(visible)} elements, {len(edges)} directed relationships")


def overlap(one, two):
    return min(one[2], two[2]) > max(one[0], two[0]) and min(one[3], two[3]) > max(one[1], two[1])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("workspace")
    parser.add_argument("layout")
    parser.add_argument("output")
    parser.add_argument("--font", help="Path to a font with the glyphs required by the model")
    args = parser.parse_args()
    try:
        workspace, layout = (json.loads(local_file(path).read_text(encoding="utf-8"))
                             for path in (args.workspace, args.layout))
        output = local_file(args.output)
        if output.suffix.lower() != ".png" or output.exists():
            raise ValueError("Choose a new workshop-local PNG output.")
        output.parent.mkdir(parents=True, exist_ok=True)
        render(workspace, layout, output, args.font)
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
