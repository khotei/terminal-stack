# Python's `with`, by lessons that run

**The goal:** "I write try/finally around every connection. Show me how `with` does it for me."

**Versions:** Python 3.9.6, the one installed. They know `try` / `finally`, generators and
classes with `__enter__` and `__exit__`, in the same Python.
**Source:** in the installation: `python3 -c "import contextlib; print(contextlib.__file__)"`.
**Defaults taken:** the folder, comments in English, a pool of connections as the subject.

## Map

| They know | Here | | Source | Where the likeness ends |
|---|---|---|---|---|
| a class with `__enter__` and `__exit__` | `@contextmanager` over a generator | different | `contextlib.py › _GeneratorContextManager` | one function holds both halves, split at the `yield`; its object serves one `with` |
| `try` / `finally` around each use | the same, once, around the `yield` | direct | `contextlib.py › _GeneratorContextManager` | the block's error arrives at the `yield` |

## Lessons

| Lesson | Question | State |
|---|---|---|
| `l01-with` | How does one `yield` become a `with` block? | delivered |
| `l02-close` | How does an object that only has `close()` get a `with`? | draft |

Skipped: the async half, `AbstractContextManager`.

## Corrections and wishes

- `l01-with`, answer 1: "the other two pass, since their blocks end well" → each has its own reason: the
  block of "lets the block's error through" raises, and the error still leaves the `with`. Shown by
  making change 1.
- `l01-with`, step 2: "its object serves any number of `with` blocks" → many, one after another: one
  block inside another on the same object loses a connection. Shown by running both.
- `l01-with`, step 2: "into something `with` accepts" → "into one whose result `with` accepts": `with borrow:`
  raises `AttributeError`. Shown by running it.
- A check that counts passes when another item comes back: compare the item itself, and one that must stay.
  The same for an error: the one that was raised, not its type.
- An exercise whose every block fails takes an `except` for a `finally`: run a block that ends well too.
- A check that fails its block with a known error passes an `except` that names it: fail with an error class
  declared inside the test, which the code under test cannot name.
