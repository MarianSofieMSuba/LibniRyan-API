from flask import Flask, jsonify, request
 
tricycle_booking = Flask(__name__)
 
rides = [
    {"id": 1,"name": "Renejay", "pickup": "Mabiga", "dropoff": "Madapdap", "status": "Completed"},
    {"id": 2,"name": "Gilbert", "pickup": "Atlu Bola", "dropoff": "Dolores", "status": "Pending"},
    {"id": 3,"name": "Albert", "pickup": "Saudi", "dropoff": "Camachilles", "status": "Cancelled"},
    {"id": 4,"name": "Berto", "pickup": "Madapdap", "dropoff": "Bundagul", "status": "Completed"},
    {"id": 5,"name": "Jipre", "pickup": "Xevera", "dropoff": "Tabun", "status": "Pending"},
]

# We added reusable helper function to eliminate duplicate search loops
def find_ride(ride_id):
    return next((ride for ride in rides if ride["id"] == ride_id), None)


 ## Endpoint 1 
@tricycle_booking.route('/rides', methods=['GET'])
def get_rides():
    return jsonify(rides), 200



 ## endpoint 2
@tricycle_booking.route("/rides/<int:ride_id>", methods=["GET"])
def get_ride(ride_id):
    # We replaced the manual 'for ride in rides:' loop with the helper function
    ride = find_ride(ride_id)
    if not ride:
        return jsonify({"error": "Ride not found"}), 404
    return jsonify(ride), 200



 # endpoint 3
@tricycle_booking.route("/rides", methods=["POST"])
def book_ride():
    data = request.get_json(silent=True) or {}
    for field in ["name", "pickup", "dropoff"]:
        if not data.get(field):
            return jsonify({"error": "Missing required fields"}), 400
    new_booking = {
        "id": max([ride["id"] for ride in rides], default=0) + 1,
        "name": data["name"],
        "pickup": data["pickup"],
        "dropoff": data["dropoff"],
        "status": "Pending"
    }
    rides.append(new_booking)
    return jsonify(new_booking), 201




# endpoint 4
@tricycle_booking.route("/rides/<int:ride_id>/status", methods=["PUT"])
def update_status(ride_id):
    data = request.get_json(silent=True) or {}
    if data.get("status") not in ["Pending", "Completed", "Cancelled"]:
        return jsonify({"error": "Invalid status"}), 400
    
    # We Replaced the manual 'for ride in rides:' loop with the helper function
    ride = find_ride(ride_id)
    if not ride:
        return jsonify({"error": "Ride not found"}), 404
        
    ride["status"] = data["status"]
    return jsonify(ride), 200



# endpoint 5
@tricycle_booking.route("/rides/<int:ride_id>", methods=["DELETE"])
def delete_ride(ride_id):
    # We replaced the manual 'for ride in rides:' loop with the helper function
    ride = find_ride(ride_id)
    if not ride:
        return jsonify({"error": "Ride not found"}), 404
        
    rides.remove(ride)
    return jsonify({"message": f"Ride {ride_id} deleted"}), 200


if __name__ == "__main__":
    tricycle_booking.run(debug=True, port=8800)