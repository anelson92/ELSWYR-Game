from flask import Flask, request, jsonify 
import requests

## create an instance of the flask class, __name__ is the shortcut for flask 
## to know where to look for resources
app = Flask(__name__)

## route tells flask which URL should trigger our function get_zip_code()
@app.route("/zip", methods=["GET"])

## 
def get_zip_info():

    ## treat zip as a str because otherwise leading zeros will be removed
    user_input = request.args.get("zip")

    ## if a zip entered is not long enough or not digits, return an error message and 
    ## status code 
    if user_input is None or len(user_input) != 5 or not user_input.isdigit(): 
        return jsonify({"error": "Valid 5-digit zip code required"}), 400

    ## zip API url with inputted literal from our users' input
    url = f"http://api.zippopotam.us/us/{user_input}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            return jsonify({"error": "ZIP code not found"}), 404

        response.raise_for_status()
        data = response.json()

        ## extract city & state (return the first item in 'place name' and 'state')
        location = {
            "zip": user_input,
            "city": data["places"][0]["place name"],
            "state": data["places"][0]["state"]
        }

        return jsonify(location)

    ## bad gateway status code for unable to return a valid response
    except requests.RequestException:
        return jsonify({"error": "Unable to retrieve location"}), 502


if __name__ == "__main__":
    app.run(port=5001)
