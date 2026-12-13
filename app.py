class Trip:
    def __init__(self, name, destination, budget):
        self.name = name
        self.destination = destination
        self.budget = budget

    def show_info(self):
        print(f"Поездка: {self.name}")
        print(f"Место назначения: {self.destination}")
        print(f"Бюджет: {self.budget} руб.")


trip = Trip("Летний отпуск", "Испания", 120000)
trip.show_info()
