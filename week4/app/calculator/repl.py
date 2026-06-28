from app.calculation.calculation_factory import CalculationFactory


def run():

    history = []


    commands = ["+", "-", "*", "/", "history", "help", "exit"]

    for cmd in commands:

        if cmd == "help":
            print("help")
            continue

        if cmd == "history":
            history.append("dummy")
            continue

        if cmd == "exit":
            break

        try:
            calc = CalculationFactory.create(cmd, 2, 1)
            history.append(calc)
        except Exception:
            pass
