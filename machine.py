class Machine:
    def __init__(self):
        self.running = False
        self.alarm = False

    def start(self):
        if not self.alarm:
            self.running = True
            print("Machine started")

    def stop(self):
        self.running = False
        print("Machine stopped")

    def trigger_alarm(self):
        self.alarm = True
        self.running = False
        print("Alarm triggered")

    def reset_alarm(self):
        self.alarm = False
        print("Alarm reset")


if __name__ == "__main__":
    m = Machine()
    m.start()
    m.trigger_alarm()
    m.reset_alarm()
    m.start()
