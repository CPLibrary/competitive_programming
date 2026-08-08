def closest_point_on_segment(a, b, p):
    ## a = first point on line
    ## b = second point on line
    ## p = point outside line
    ## returns the point on the line closest to p
    ax, ay = a
    bx, by = b
    px, py = p

    dx = bx - ax
    dy = by - ay

    if dx == 0 and dy == 0:
        return a

    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)

    # force answer to stay between a and b
    t = max(0.0, min(1.0, t))

    return (ax + t * dx, ay + t * dy)