# Django Signal 
I have added the code snippet into the `Signal.py` file for given three questions.

# Rectangle Project (Django Assignment - Accuknox)

This is a minimal Django project created as part of a trainee assignment at Accuknox.  
The project demonstrates:
- A custom `Rectangle` class in Python that is iterable.
- Exposing the Rectangle iteration result via a Django view at `/rectangle/`.

### Features
- Iterating over a `Rectangle` instance returns:
  ```json
  [
    {"length": <VALUE_OF_LENGTH>},
    {"width": <VALUE_OF_WIDTH>}
  ]
