# CS361 (Group 17) - Large Pool Microservice: Duplicate Data Detector

**What does this microservice do?**

This microservice detects duplicates within a JSON list passed to it in the body of a POST request, and returns a list of those duplicates with their indices.

**How do I request data from this microservice?**

To request data from this microservice, make an `HTTP POST request` to the `/duplicates` endpoint.

_Example call:_ `POST http://127.0.0.1:8000/duplicates`

JSON body:
```yaml
[
  {
    "name": "Martin",
    "species": "fish"
  },
  {
    "name": "Carlos",
    "species": "dog"
  },
  {
    "name": "Fred",
    "species": "cat"
  },
  {
    "name": "Martin",
    "species": "fish"
  }
]
```

**How will I receive data from this microservice?**

The microservice returns a `JSON list` containing the indices of found duplicates and what exactly the duplicated data was.

_Example response:_

Status code: `200`
```yaml
[
  {
    "0": {
      "name": "Martin",
      "species": "fish"
    }
  },
  {
    "3": {
      "name": "Martin",
      "species": "fish"
    }
  }
]
```