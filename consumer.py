import requests

url = "http://127.0.0.1:8800"


# Endpoint 1: Get all rides
def get_rides():
    response = requests.get(f"{url}/rides")
    return response


# Endpoint 2: Get a specific ride
def get_ride(ride_id):
    response = requests.get(f"{url}/rides/{ride_id}")
    return response


# Endpoint 3: Book a new ride
def book_ride(data):
    response = requests.post(f"{url}/rides", json=data)
    return response


# Endpoint 4: Update ride status
def update_status(ride_id, data):
    response = requests.put(f"{url}/rides/{ride_id}/status", json=data)
    return response


# Endpoint 5: Delete a ride
def delete_ride(ride_id):
    response = requests.delete(f"{url}/rides/{ride_id}")
    return response


# Endpoint 6: Get booking stats
def get_stats():
    response = requests.get(f"{url}/rides/stats")
    return response


# Check the result of each request
def check_response(response, expected):
    print("Expected Status:", expected)
    print("Actual Status:", response.status_code)
    try:
        print("Response:", response.json())
    except Exception:
        print("Response Text:", response.text)

    if response.status_code == expected:
        print("Test Passed!")
        return 1
    else:
        print("Test Failed!")
        return 0


def main():
    passed = 0
    total = 10
    skipped = 0

    # SUCCESS TESTS

    print("------------------------")
    print("1. GET ALL RIDES")
    response = get_rides()
    passed += check_response(response, 200)

    print("------------------------")
    print("2. GET SPECIFIC RIDE")
    response = get_ride(1)
    passed += check_response(response, 200)

    print("------------------------")
    print("3. BOOK A RIDE")

    new_booking = {
        "name": "Cassey",
        "pickup": "Mabiga",
        "dropoff": "Xevera"
    }

    response = book_ride(new_booking)
    passed += check_response(response, 201)

    # Save the created ride ID for subsequent tests if successful
    created_id = None
    if response.status_code == 201:
        created_id = response.json().get("id")

    print("------------------------")
    print("4. UPDATE RIDE STATUS")
    target_id = created_id if created_id else 2
    status_payload = {"status": "Completed"}
    response = update_status(target_id, status_payload)
    passed += check_response(response, 200)

    print("------------------------")
    print("5. GET BOOKING STATS")
    response = get_stats()
    passed += check_response(response, 200)

    print("------------------------")
    print("6. DELETE RIDE")
    if created_id:
        response = delete_ride(created_id)
        passed += check_response(response, 200)
    else:
        print("Creation failed. Delete test skipped.")
        skipped += 1

    # ERROR TESTS

    print("------------------------")
    print("7. ERROR 404 - RIDE NOT FOUND")
    response = get_ride(999)
    passed += check_response(response, 404)

    print("------------------------")
    print("8. ERROR 400 - MISSING REQUIRED FIELDS (BOOKING)")
    response = book_ride({})
    passed += check_response(response, 400)

    print("------------------------")
    print("9. ERROR 400 - INVALID STATUS UPDATE")
    response = update_status(1, {"status": "Flying"})
    passed += check_response(response, 400)

    print("------------------------")
    print("10. ERROR 404 - DELETE NONEXISTENT RIDE")
    response = delete_ride(999)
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


if _name_ == "_main_":
    main()