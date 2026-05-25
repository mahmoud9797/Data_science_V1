def calclulate_dot_vector(vector1, vector2):
    """
    calculate the dot product of two sequences
    """
    if len(vector1) != len(vector2):
        raise ValueError("vector must be the exact the same length to calculate a dot prodjct")
    
    return sum(x*y for x,y in zip(vector1, vector2))