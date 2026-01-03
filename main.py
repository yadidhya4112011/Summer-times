# Program to check suitable clothes based on temperature

temperature = int(input("Enter the temperature in °C: "))

if temperature >= 25:
    print("It is warm. Rohan can wear light and soft clothes.")
elif temperature >= 15 and temperature < 25:
    print("The weather is cool. Rohan should wear light clothes with a thin jacket.")
else:
    print("It is cold. Rohan should wear a jacket or pullover to stay warm.")
