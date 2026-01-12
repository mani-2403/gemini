import os
import sys

print("=" * 60)
print("Testing TensorFlow/Keras Installation and Model Loading")
print("=" * 60)

# Test TensorFlow import
print("\n1. Testing TensorFlow import...")
try:
    import tensorflow as tf
    print("   [OK] TensorFlow imported successfully")
    try:
        print(f"   TensorFlow version: {tf.__version__}")
    except:
        print("   (Version info not available)")
except Exception as e:
    print(f"   [ERROR] TensorFlow import failed: {e}")
    sys.exit(1)

# Test Keras import
print("\n2. Testing Keras import...")
keras_module = None
try:
    from tensorflow import keras
    keras_module = keras
    print("   [OK] TensorFlow.keras imported successfully")
except Exception as e:
    print(f"   [WARN] TensorFlow.keras import failed: {e}")
    try:
        import keras
        keras_module = keras
        print("   [OK] Standalone Keras imported successfully")
    except Exception as e2:
        print(f"   [ERROR] Standalone Keras import also failed: {e2}")
        sys.exit(1)

# Test model file existence
print("\n3. Testing model file...")
model_path = r"models/skin_model_quantized.tflite"
if os.path.exists(model_path):
    file_size = os.path.getsize(model_path) / (1024 * 1024)  # MB
    print(f"   [OK] Model file exists: {model_path}")
    print(f"   File size: {file_size:.2f} MB")
else:
    print(f"   [ERROR] Model file not found: {model_path}")
    sys.exit(1)

# Test model loading
print("\n4. Testing model loading...")
model = None
try:
    # Try different loading methods
    try:
        model = keras_module.models.load_model(model_path)
        print("   [OK] Model loaded using keras.models.load_model")
    except Exception as e1:
        print(f"   [WARN] Method 1 failed: {e1}")
        try:
            model = tf.keras.models.load_model(model_path)
            print("   [OK] Model loaded using tf.keras.models.load_model")
        except Exception as e2:
            print(f"   [WARN] Method 2 failed: {e2}")
            try:
                from tensorflow.keras.models import load_model
                model = load_model(model_path)
                print("   [OK] Model loaded using direct import")
            except Exception as e3:
                print(f"   [ERROR] Method 3 failed: {e3}")
                raise e3
    
    if model is None:
        raise Exception("All loading methods failed")
    
    # Test model summary
    print("\n5. Model information:")
    try:
        print(f"   Model input shape: {model.input_shape}")
        print(f"   Model output shape: {model.output_shape}")
        print(f"   Model layers: {len(model.layers)}")
    except Exception as e:
        print(f"   Could not get model details: {e}")
    
    print("\n" + "=" * 60)
    print("[SUCCESS] ALL TESTS PASSED - Model can be loaded successfully!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n   [ERROR] Model loading failed: {e}")
    print(f"   Error type: {type(e).__name__}")
    import traceback
    print("\n   Full traceback:")
    traceback.print_exc()
    sys.exit(1)
