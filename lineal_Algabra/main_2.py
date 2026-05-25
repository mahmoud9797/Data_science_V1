import vector_math_2

def main():
    magnitude_a = 5
    magnitude_b = 10
    angle = 60

    result = vector_math_2.calculate_dot_product_angle(magnitude_a, magnitude_b, angle)

    print(f"Magnitude of vector a: {magnitude_a}")
    print(f"Magnitude of vector b: {magnitude_b}")
    print(f"Angle between them: {angle}")

    print(f"The dot product is: {result:.4f}")


if __name__ == "__main_2__":
    main()