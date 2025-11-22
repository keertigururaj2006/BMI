import sys

if len(sys.argv) != 3:
    print("Usage: python bmi_calculator.py <weight> <height>")
    sys.exit(1)

weight = float(sys.argv[1])
height = float(sys.argv[2])

bmi = weight / (height * height)

print("BMI =", bmi)
