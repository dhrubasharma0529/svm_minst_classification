import streamlit as st
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from prediction_pipeline import predict_number
st.title("This web will predict the number on the basis of the input values")
uploaded_file = st.file_uploader("Choose an image", type=['jpg','png','jpeg'])
if uploaded_file:
    image = Image.open(uploaded_file).convert("L")
    resize_image = image.resize((28,28))
    value = np.array(resize_image)
    flatten_value = value.flatten()
    listedflatten = list(map(int,flatten_value))
    st.image(image,caption="uploaded_image",use_column_width=True)
    submit = st.button("Enter the submit button")
    if submit:
        result = predict_number(listedflatten)
        st.success({"result":int(result)})
    
