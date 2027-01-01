# Weather module
# Western Governors University
# Created September 2024

class Weather:

    def __init__(self, fh, fl, numberTemperatures, ws, wc):
        self.fh = fh
        self.fl = fl
        self.numberTemperatures = numberTemperatures
        self.ws = ws
        self.wc = wc
        self.description = ""

    def determine_description(self):
        descriptions = {
            'P': 'Partly Cloudy',
            'S': 'Sunny',
            'C': 'Cloudy',
            'R': 'Rainy',
            'T': 'Thunderstorms'
        }

        self.description = descriptions.get(
            self.wc, "Unknown Weather"
        )

    def display_today_weather(self):
        print("\nToday's Weather")
        print("-----------------------")
        print(f"Weather: {self.description}")
        print(f"High Temperature: {self.fh[0]} F")
        print(f"Low Temperature: {self.fl[0]} F")
        print(f"Wind Speed: {self.ws} MPH")

    def display_weekly_weather(self):
        days = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"
        ]

        print("\nWeekly Weather Forecast")
        print("-----------------------")

        for i in range(self.numberTemperatures):
            print(
                f"{days[i]}: High {self.fh[i]} F, "
                f"Low {self.fl[i]} F"
            )
we