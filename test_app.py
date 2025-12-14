import streamlit as st

st.title("🔍 Test App")
st.write("If you can see this, Streamlit is working!")

# Test the model import
try:
    from model import FakeNewsDetector
    st.success("✅ Model imported successfully!")
    
    # Test model creation
    detector = FakeNewsDetector()
    st.success("✅ Model created successfully!")
    
    # Test prediction
    test_text = "This is a test article."
    prediction, confidence = detector.predict(test_text)
    st.success(f"✅ Prediction works! Result: {prediction} ({confidence:.1f}%)")
    
except Exception as e:
    st.error(f"❌ Error: {str(e)}")
    st.error("Check the console for detailed error information.")