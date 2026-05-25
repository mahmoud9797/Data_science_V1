import math
def calculate_dot_product_angle(mag1, mag2, angle_degrees):
    """calculate the dot product of two vectors using thier magnitudes
    and the angle between them (in degrees)"""

    #convert the angle from degree to radian as the math.cos expect the radian
    angle_radians = math.radians(angle_degrees)

    #apply the geometric formula mag1*mag2*cos(theta)
    dot_product = mag1 * mag2 * math.cos(angle_radians)

    return dot_product
    