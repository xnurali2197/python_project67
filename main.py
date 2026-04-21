class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def get_count(self):
        return self.count

    def reset(self):
        self.count = 0

class CounterCollection:
    def __init__(self):
        self.counters = {}

    def add_counter(self, name):
        self.counters[name] = Counter()

    def remove_counter(self, name):
        if name in self.counters:
            del self.counters[name]

    def get_counter(self, name):
        if name in self.counters:
            return self.counters[name]
        else:
            return None

    def list_counters(self):
        return list(self.counters.keys())

def main():
    collection = CounterCollection()
    collection.add_counter("counter1")
    collection.add_counter("counter2")

    counter1 = collection.get_counter("counter1")
    counter2 = collection.get_counter("counter2")

    counter1.increment()
    counter1.increment()
    counter2.increment()

    print(counter1.get_count()) 
    print(counter2.get_count()) 

    collection.remove_counter("counter2")
    print(collection.list_counters())

    counter1.reset()
    print(counter1.get_count())

if __name__ == "__main__":
    main()