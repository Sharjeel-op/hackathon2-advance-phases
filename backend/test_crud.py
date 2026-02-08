"""
Test script to verify the Task CRUD endpoints implementation
"""
import sys
from pathlib import Path

# Add backend to path so we can import modules
sys.path.append(str(Path(__file__).parent))

def test_crud_endpoints_structure():
    """Test that the CRUD endpoints are properly structured"""
    try:
        # Try importing the router to check if it's properly structured
        from routes.tasks import router
        
        # Check that the router has the expected routes
        routes = [route.path for route in router.routes]
        
        expected_routes = [
            "/api/tasks/",
            "/api/tasks/{task_id}",
            "/api/tasks/{task_id}/complete"
        ]
        
        print("Routes in the task router:")
        for route in routes:
            print(f"  - {route}")
        
        # Check if all expected routes exist
        missing_routes = []
        for expected_route in expected_routes:
            if expected_route not in routes:
                missing_routes.append(expected_route)
        
        if missing_routes:
            print(f"Missing routes: {missing_routes}")
            return False
        else:
            print("✓ All expected CRUD routes are present")
            
            # Check that the routes have the correct methods
            route_methods = {}
            for route in router.routes:
                route_methods[route.path] = [method for method in route.methods]
            
            print("\nRoute methods:")
            for route, methods in route_methods.items():
                print(f"  - {route}: {methods}")
                
            # Verify the main CRUD operations have correct methods
            if 'POST' in route_methods.get('/api/tasks/', []) and 'GET' in route_methods.get('/api/tasks/', []):
                print("✓ POST and GET for /api/tasks/ (create/list) are present")
            else:
                print("✗ Missing POST or GET for /api/tasks/")
                return False
                
            if 'GET' in route_methods.get('/api/tasks/{task_id}', []) and \
               'PUT' in route_methods.get('/api/tasks/{task_id}', []) and \
               'DELETE' in route_methods.get('/api/tasks/{task_id}', []):
                print("✓ GET, PUT, DELETE for /api/tasks/{task_id} are present")
            else:
                print("✗ Missing one of GET, PUT, DELETE for /api/tasks/{task_id}")
                return False
                
            if 'PATCH' in route_methods.get('/api/tasks/{task_id}/complete', []):
                print("✓ PATCH for /api/tasks/{task_id}/complete is present")
            else:
                print("✗ Missing PATCH for /api/tasks/{task_id}/complete")
                return False
            
            return True
            
    except ImportError as e:
        print(f"Import error: {e}")
        return False
    except Exception as e:
        print(f"Error during CRUD test: {e}")
        return False

if __name__ == "__main__":
    success = test_crud_endpoints_structure()
    if success:
        print("\nTask CRUD endpoints structure test PASSED!")
    else:
        print("\nTask CRUD endpoints structure test FAILED!")