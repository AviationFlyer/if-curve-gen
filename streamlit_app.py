import streamlit as st
import math

st.title("Slope Generator for IF Scenery Editor")
st.write(
    "Notes: A project unaffiliated with Infinite Flight. Uses simple parabola equation with 5 layer set up in meters."
)
st.write(
    "Instructions to use: Using a taxiway/roadway line, measure the length of your buidling that is parallel to the sloping direction. Find peak height of building. Input those numbers, then follow instructions.")

length = round(st.number_input("Length of Side: "), 2)
vertexheight = st.number_input("Peak Height: ")
if length > 0 and vertexheight > 0:
    vertexlength = length / 2


    layer1height = vertexheight / 5
    layer2height= 2 * (vertexheight / 5)
    layer3height = 3 * (vertexheight / 5)
    layer4height = 4 * (vertexheight / 5)
    layer5height = 5 * (vertexheight / 5)

    stretchfactor = -vertexheight / vertexlength**2

    layer2length = round(vertexlength - math.sqrt((layer1height - vertexheight) / stretchfactor), 2)
    layer3length = round(vertexlength - math.sqrt((layer2height - vertexheight) / stretchfactor), 2)
    layer4length = round(vertexlength - math.sqrt((layer3height - vertexheight) / stretchfactor), 2)
    layer5length = round(vertexlength - math.sqrt((layer4height - vertexheight) / stretchfactor), 2)

    st.write('Each layer should be ' + str(layer1height) + '.')
    st.write('The first layer should go the full length of ' + str(length) + '.')
    st.write('The second layer should go in by ' + str(layer2length) + ' on both sides.')
    st.write('The third layer should go in by ' + str(layer3length) + ' on both sides.')
    st.write('The fourth layer should go in by ' + str(layer4length) + ' on both sides.')
    st.write('The fifth layer should go in by ' + str(layer5length) + ' on both sides.')
