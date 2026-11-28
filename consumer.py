import requests

url = "http://127.0.0.1:5133"


# Endpoint 1: Get all books
def get_books():
    response = requests.get(f"{url}/api/books")
    return response


# Endpoint 2: Get a specific book
def get_book(book_id):
    response = requests.get(f"{url}/api/books/{book_id}")
    return response


# Endpoint 3: Add a book
def add_book(data):
    response = requests.post(f"{url}/api/books", json=data)
    return response


# Endpoint 4: Borrow a book
def borrow_book(data):
    response = requests.post(f"{url}/api/borrow", json=data)
    return response


# Endpoint 5: Return a book
def return_book(transaction_id):
    response = requests.put(f"{url}/api/return/{transaction_id}")
    return response


# Check the result of each request
def check_response(response, expected):
    print("Expected Status:", expected)
    print("Actual Status:", response.status_code)
    print("Response:", response.json())

    if response.status_code == expected:
        print("Test Passed!")
        return 1
    else:
        print("Test Failed!")
        return 0


def main():
    passed = 0
    total = 11
    skipped = 0

    # SUCCESS TESTS

    print("------------------------")
    print("1. GET ALL BOOKS")
    response = get_books()
    passed += check_response(response, 200)

    print("------------------------")
    print("2. GET SPECIFIC BOOK")
    response = get_book(1)
    passed += check_response(response, 200)

    print("------------------------")
    print("3. ADD BOOK")

    book = {
        "title": "Noli Me Tangere",
        "author": "Jose Rizal",
        "copies": 5
    }

    response = add_book(book)
    passed += check_response(response, 201)

    print("------------------------")
    print("4. BORROW BOOK")

    borrow = {
        "student_id": "2026-001",
        "book_id": 1
    }

    response = borrow_book(borrow)
    passed += check_response(response, 201)

    print("------------------------")
    print("5. RETURN BOOK")

    if response.status_code == 201:
        transaction_id = response.json()["data"]["transaction_id"]
        response = return_book(transaction_id)
        passed += check_response(response, 200)

        print("------------------------")
        print("6. ERROR 409 - BOOK ALREADY RETURNED")
        response = return_book(transaction_id)
        passed += check_response(response, 409)

    else:
        print("Borrowing failed. Return tests skipped.")
        skipped += 2

    # ERROR TESTS

    print("------------------------")
    print("7. ERROR 404 - BOOK NOT FOUND")
    response = get_book(999)
    passed += check_response(response, 404)

    print("------------------------")
    print("8. ERROR 400 - INVALID BOOK INFORMATION")
    response = add_book({})
    passed += check_response(response, 400)

    print("------------------------")
    print("9. ERROR 400 - INVALID BORROW INFORMATION")
    response = borrow_book({})
    passed += check_response(response, 400)

    print("------------------------")
    print("10. ERROR 404 - BORROW NONEXISTENT BOOK")

    invalid_borrow = {
        "student_id": "2026-001",
        "book_id": 999
    }

    response = borrow_book(invalid_borrow)
    passed += check_response(response, 404)

    print("------------------------")
    print("11. ERROR 404 - TRANSACTION NOT FOUND")
    response = return_book(999)
    passed += check_response(response, 404)

    # SUMMARY REPORT

    print("------------------------")
    print("API SUMMARY REPORT")
    print("------------------------")
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed - skipped}")
    print(f"Skipped: {skipped}")
    print("------------------------")


main()