import vector_math_1
def main():
    v1 = [1, 2, 3]
    v2 = [4, 5, 6]

    try:
        result = vector_math_1.calclulate_dot_vector(v1, v2)
        print(f"vector1: {v1}")
        print(f"vector2: {v2}")
        print(f"the dot product is: {result}")
    except ValueError as e:
        print(f"Error {e}")
if __name__ == "__main_1__":
    main()