"""Exercise the public lesson operations with fixed, independently chosen answers."""

from behave import given, then, when

from lesson import EchoHeard, clap, reopen


@given("a fresh lesson")
def fresh(context):
    context.history = []


@given("a previous echo at {metres:d} metres after {delay:g} second")
@given("a previous echo at {metres:d} metres after {delay:g} seconds")
def previous(context, metres, delay):
    if "history" not in context:
        fresh(context)
    context.history.append(EchoHeard(metres, delay))


@when("I clap {metres:d} metres from the wall")
def experiment(context, metres):
    context.before = context.history.copy()
    context.result = clap(context.history, metres)


@when("I reopen the lesson")
def restore(context):
    context.before = context.history.copy()
    context.result = reopen(context.history)


@then("the reported delay is {delay:g} second")
@then("the reported delay is {delay:g} seconds")
def reported(context, delay):
    assert context.result == delay, f"Expected {delay} s, got {context.result!r}"


@then("the only new event is an echo at {metres:d} metres after {delay:g} second")
@then("the only new event is an echo at {metres:d} metres after {delay:g} seconds")
def recorded(context, metres, delay):
    expected = [*context.before, EchoHeard(metres, delay)]
    assert context.history == expected, f"Expected {expected}, got {context.history}"


@then('the lesson tells me "{message}"')
def correction(context, message):
    assert context.result == message, f"Expected {message!r}, got {context.result!r}"


@then("I see the experiment at {metres:d} metres with a delay of {delay:g} seconds")
def last_experiment(context, metres, delay):
    assert context.result == (metres, delay), f"Unexpected experiment {context.result!r}"


@then("the history is unchanged")
def unchanged(context):
    assert context.history == context.before, f"History changed to {context.history}"
