import nox


@nox.session
def check(session):
    session.run(
        "python", "-m", "compileall", "-q",
        "Instruments", "cryocon.py", "gui.py"
    )