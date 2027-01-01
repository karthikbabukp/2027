def change_case(func):
    def wrapper():
        result = func()
        if result is None:
            return None
        return result.upper()
    return wrapper

@change_case
def greet():
    source = input("Enter your name or e/E to quit: ")
    if source.lower() == "e":
        return None
    return source

running = True
while running:
    choice = greet()
    if choice is not None:
        print(choice)
    else:
        recheck = input("Play again? (y/n): ")
        if recheck.lower() != "y":
            print("You chose to quit.  Bye!")
            break


"""
PHASE 1: Setup (runs once)
│
├─ 1. def change_case(func)        → function is stored, not run
│
├─ 2. @change_case / def greet()
│     └─ greet = change_case(greet)
│           ├─ func = original greet
│           ├─ define wrapper()     → not run yet
│           └─ return wrapper       → the name "greet" now means wrapper
│
└─ 3. running = True


PHASE 2: Main loop
│
while running:
│
├─ choice = greet()                 ← actually calls wrapper()
│   │
│   └─ wrapper()
│       ├─ result = func()          ← calls the original greet
│       │   │
│       │   └─ original greet()
│       │       ├─ source = input("Enter your name or e/E to quit: ")
│       │       └─ if source.lower() == "e"
│       │            ├─ True  → return None
│       │            └─ False → return source
│       │
│       └─ if result is None
│            ├─ True  → return None
│            └─ False → return result.upper()
│
└─ if choice is not None
     │
     ├─ True  → print(choice) → back to "while running"
     │
     └─ False → recheck = input("Play again? (y/n): ")
                 └─ if recheck.lower() != "y"
                      ├─ True  → print("You chose to quit.  Bye!")
                      │          break → PROGRAM ENDS
                      │
                      └─ False → back to "while running"
"""



