"""
Test script to verify JWT authentication functionality
"""
import os
import jwt
from datetime import datetime, timedelta

def test_jwt_functionality():
    """Test that JWT encoding/decoding works properly"""
    try:
        # Set a mock secret key for testing
        secret_key = "test_secret_key_for_testing_purposes_only"
        os.environ["BETTER_AUTH_SECRET"] = secret_key
        
        # Create a test payload with a user_id
        payload = {
            "user_id": "test_user_123",
            "exp": datetime.utcnow() + timedelta(hours=1),
            "iat": datetime.utcnow()
        }
        
        # Encode the token
        token = jwt.encode(payload, secret_key, algorithm="HS256")
        print(f"Encoded token: {token}")
        
        # Decode the token to verify it works
        decoded_payload = jwt.decode(token, secret_key, algorithms=["HS256"])
        print(f"Decoded payload: {decoded_payload}")
        
        # Verify the user_id is in the payload
        user_id = decoded_payload.get("user_id") or decoded_payload.get("sub")
        if user_id:
            print(f"✓ Successfully extracted user_id: {user_id}")
            return True
        else:
            print("✗ Failed to extract user_id from token")
            return False
            
    except Exception as e:
        print(f"Error during JWT test: {e}")
        return False

if __name__ == "__main__":
    success = test_jwt_functionality()
    if success:
        print("\nJWT functionality test PASSED!")
    else:
        print("\nJWT functionality test FAILED!")