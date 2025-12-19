import streamlit as st

st.title("BMI Calculator")
st.write("Healthy - Simple - No oily food from TG")

#Input fields
height = st.number_input("Enter your Height(cm)", min_value=50.0)
weight = st.number_input("Enter your Weight(kg)", min_value=10.0)

diet_type = st.selectbox(
    "Select Diet Preference",
    ["Veg", "Non-Veg"]
)

#Button
if st.button("Calculate BMI"):
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    st.success(f"Your BMI is: {bmi:.2f}")

    if bmi < 18.5:
        category = "Underweight"
        st.info("Category: Underweight")
    elif bmi < 25:
        category = "Noraml"
        st.success("Category: Normal")
    elif bmi < 30:
        category = "Overweight"
        st.warning("Category: Overweight")
    else:
        category = "Obese"
        st.error("Category: Obese")

    st.divider()
    st.subheader("Recommended Diet Plan (No Oil, Simple)")

    if diet_type == "Veg":
        if category in ["Overweight", "Obese"]:
            st.write("""
               **Veg Diet - Weight Loss**
                     
            **Breakfast**
            - Oats / Poha (less oil)
            - Fruit (Apple / Papaya), Vegitable Salad

            **Lunch**
            - 1-2 Roti 
            - Dal, Chana, panner, soya bean, mix matki, kidney beans 
            - Sabzi (boiled / less oil)

            **Dinner**
            - Dal Chawal (Small amount) 
            - panner paratha, soyebean with roti, Lentils , Beans
            """)
        else: 
            st.write("""
               **Veg Diet - Balanced**

            **Breakfast**
            - Vegetable upma / oats
            - Fruit 
            - Milk with Dry Fruits

            **Lunch**
            - Roti + Dal, lentails, soyebean, Panner , (with Salad)
            - Curd

            **Dinner**
            - Rice , Panner Bhurji, ramja rice, soye bean rice
            - boiled potatos
                             
            """)
    else:
        if category in ["Overweight", "Obese"]:
            st.write("""
               **Non-Veg Diet - Weight Loss**
        
            **Breakfast**
            - Boiled eggs (2), Dry fruits
            - Fruit

            **Lunch**
            - Rice / Roti (small portion)
            - chicken curry, fried fish (less oil)
            - Salad

            **Dinner**
            - Grilled / boiled chicken or fish 
            - Salad              
            - Roti 1,1.5 / half bowl rice
            """)
        else:
            st.write("""
               **Non-Veg Diet - Balanced**
            
            **Breakfast**
            - Omelette (less oil)
            - Brown bread

            **Lunch**
            - Roti / Rice
            - Chicken curry, Fish curry, 

            **Dinner**
            - Eggs or chicken
            - Vegetables
            - Rice / Roti          
            """)
    st.divider()
    st.caption("⚠️ Avoid fired food, bakery items, sugary drinks")

    
    