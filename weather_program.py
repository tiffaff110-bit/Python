# Main file to start the weather console-based program
# Western Governors University
# Created September 2024

from weather_module import Weather


def main():

    # Main variables
    fh = [78, 76, 80, 82, 85, 79, 75]
    fl = [75, 70, 75, 76, 75, 70, 69]

    ws = 9
    numberTemperatures = 7
    wc = 'P'

    # Initialize Weather object
    w = Weather(fh, fl, numberTemperatures, ws, wc)

    # Call methods to determine and display weather information
    w.determine_description()
    w.display_today_weather()
    w.display_weekly_weather()


if __name__ == "__main__":
    main()
