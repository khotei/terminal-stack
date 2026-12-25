"""
How does one `yield` become a `with` block?

    with borrow(pool) as c:  ──__enter__──▶ next(generator) ──runs to the yield──▶ c
        the block
    the block ends           ──__exit__───▶ next(generator)
    the block raises         ──__exit__───▶ generator.throw(error)

Read STEP 1 to STEP 4, then the changes to try. The markers:
↪️ the habit it replaces · 🔬 how it works inside, with the source to open ·
⚠️ a trap · 🧪 a change to try: guess first, undo it before the next;
the answers are at the end of the file

The library: `contextlib` of Python 3.9.6. Its file:
  $ python3 -c "import contextlib; print(contextlib.__file__)"
Run, from the course's folder: the checks, then the script.
  $ python3 -m unittest discover -v -s l01-with -p 'test_*.py'
  $ python3 l01-with/borrow.py
Your turn: a check that fails until you solve it.
  $ python3 -m unittest discover -s l01-with -p 'exercise_*.py'
"""
from contextlib import contextmanager


# STEP 1. The pool: a plain list of connections that nobody is using. A dict stands for each here.
def make_pool():
    return [{"name": "first"}, {"name": "second"}]


# STEP 2. The decorator turns a generator function into one whose result `with` accepts.
#
# ↪️ A class with `__enter__` and `__exit__`, written by hand for each resource.
#    Its object can serve many `with` blocks, one after another; what `borrow(pool)` returns serves one.
# 🔬 Calling `borrow(pool)` runs none of the body: it makes the generator and keeps it.
#    contextlib.py › _GeneratorContextManagerBase
@contextmanager
def borrow(pool):
    # STEP 3. Before the `yield`: what `__enter__` does.
    connection = pool.pop()
    # STEP 4. The `yield` hands the connection to the block and waits. What follows is `__exit__`.
    #
    # ↪️ The `try` / `finally` around each use of the pool. It is written once, here.
    # 🔬 An error in the block is thrown into the generator at the `yield`.
    #    contextlib.py › _GeneratorContextManager
    # ⚠️ So an `except` here that does not raise again hides the block's error from the caller.
    # 🧪 1. Delete the `try` and the `finally`, keep the two lines inside, moved left. Which check fails?
    # 🧪 2. Write `except BaseException:` in place of `finally:`. Which two checks fail?
    try:
        yield connection
    finally:
        pool.append(connection)


if __name__ == "__main__":
    pool = make_pool()
    with borrow(pool) as connection:
        print("inside:", connection["name"], "- left in the pool:", len(pool))
    print("after: left in the pool:", len(pool))

# ANSWERS
# 1. "gives it back when the block fails": the error leaves the generator at the `yield`, so the
#    line after it does not run. "gives it back after the block" passes, since that block ends
#    well; "lets the block's error through" passes, since the error still leaves the `with`.
# 2. "gives it back after the block": there is no error, so the `except` does not run. And "lets
#    the block's error through": the `except` caught it, the generator ended without raising, and
#    `with` takes that for "handled".
