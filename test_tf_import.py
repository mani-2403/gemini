import sys

print("Testing TensorFlow imports...")

# Test 1: Basic tensorflow
try:
    import tensorflow as tf
    print("[OK] tensorflow imported")
except Exception as e:
    print(f"[FAIL] tensorflow: {e}")
    sys.exit(1)

# Test 2: Try to access keras through different paths
methods = [
    ("tf.keras", lambda: tf.keras),
    ("tf.keras.models", lambda: tf.keras.models),
    ("from tensorflow import keras", lambda: __import__('tensorflow').keras),
    ("tensorflow.python.keras", lambda: __import__('tensorflow.python.keras')),
]

for name, func in methods:
    try:
        result = func()
        print(f"[OK] {name} works")
        if hasattr(result, 'models'):
            print(f"      Has 'models' attribute")
    except Exception as e:
        print(f"[FAIL] {name}: {type(e).__name__} - {str(e)[:50]}")

# Test 3: Try to find load_model
print("\nTrying to find load_model function...")
load_model_func = None

try:
    from tensorflow.keras.models import load_model
    load_model_func = load_model
    print("[OK] Found: from tensorflow.keras.models import load_model")
except Exception as e:
    print(f"[FAIL] Method 1: {e}")

if load_model_func is None:
    try:
        import tensorflow.keras.models as km
        load_model_func = km.load_model
        print("[OK] Found: tensorflow.keras.models.load_model")
    except Exception as e:
        print(f"[FAIL] Method 2: {e}")

if load_model_func is None:
    try:
        load_model_func = tf.keras.models.load_model
        print("[OK] Found: tf.keras.models.load_model")
    except Exception as e:
        print(f"[FAIL] Method 3: {e}")

if load_model_func:
    print(f"\n[SUCCESS] Found load_model function: {load_model_func}")
else:
    print("\n[ERROR] Could not find load_model function")

