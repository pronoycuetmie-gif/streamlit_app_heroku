import pickle
import streamlit as st
from streamlit_option_menu import option_menu


# loading the saved models

diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))

heart_model = pickle.load(open('heart_model.sav', 'rb'))

breast_cancer_model = pickle.load(open('breast_cancer_model.sav', 'rb'))



# sidebar for navigation

with st.sidebar:
    
    selected = option_menu('Multiple Diseases Prediction System',
                           
                            ['Diabetes Prediction', 'Heart Disease Prediction', 'Breast Cancer Prediction'],
                            
                            icons = ['file-earmark-medical', 'heart-pulse-fill', 'person-standing-dress'],   # from bootstrap icons
                            
                            default_index=0)
    



# diabetes prediction page
if selected == 'Diabetes Prediction':
    
    # page title
    st.title('Diabetes Prediction using ML')
    
    
    # getting input from user
    
    # columns for input fields
    col1, col2, col3 = st.columns(3)
    
    
    with col1:
        Pregnancies = st.number_input('Number of Pregnencies')
    
    with col2:
        Glucose = st.number_input('Glucose level')
    
    with col3:
        BloodPressure = st.number_input('Blood Pressure value')
        
    with col1:
        SkinThickness = st.number_input('Skin Thickness value')
        
    with col2:    
        Insulin = st.number_input('Insulin level')
        
    with col3:
        BMI = st.number_input('BMI value')
        
    with col1:
        DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function value')
        
    with col2:
        Age = st.number_input('Age of the person')
    
    
    # code for prediction
    
    diab_diagnosis = ''
    
    # creating a button for prediction
    if st.button('Diabetes Test Result'):
        diab_pred = diabetes_model.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
        
        if diab_pred[0] == 1:
            diab_diagnosis = 'The preson is Diabetic'
        else:
            diab_diagnosis = 'The person is Not Diabetic'
            

    st.success(diab_diagnosis)






# heart disease prediction page
elif selected == 'Heart Disease Prediction':
    
    # page title
    st.title('Heart Disease Prediction using ML')
      
        
    # getting input from user
    
    # columns for input fields
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.number_input('Age')
    
    with col2:
        sex = st.number_input('Sex')
    
    with col3:
        cp = st.number_input('Chest Pain type')
        
    with col1:
        trestbps = st.number_input('Resting Blood Pressure')
        
    with col2:    
        chol = st.number_input('Serum Cholestoral in mg/dl')
        
    with col3:
        fbs = st.number_input('Fasting Blood Sugar')
        
    with col1:
        restecg = st.number_input('Resting Electrocardiographic Results')
        
    with col2:
        thalach = st.number_input('Maximum Heart Rate Achieved')
    
    with col3:
        exang = st.number_input('Exercise Induced Angina')
        
    with col1:
        oldpeak = st.number_input('ST depression induced by exercise relative to rest')
        
    with col2:
        slope = st.number_input('The slope of the peak exercise ST segment')
    
    with col3:
        ca = st.number_input('Number of major vessels (0-3) colored by flourosopy')
        
    with col1:
        thal = st.number_input('Thal: 0 = normal; 1 = fixed defect; 2 = reversable defect')
        
    
    # code for prediction
    
    heart_diagnosis = ''
    
    # creating a button for prediction
    if st.button('Heart Diseases Test Result'):
        heart_pred = heart_model.predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
        
        if heart_pred[0] == 1:
            heart_diagnosis = 'The preson has heart diseases'
        else:
            heart_diagnosis = 'The person dont have heart diseases'
            

    st.success(heart_diagnosis)
  
    
  
    
  
    
# breast cancer prediction page
else:
    
    # page title
    st.title('Breast Cancer Prediction using ML')
    
    # getting input from user
    
    # columns for input fields
    col1, col2, col3, col4, col5 = st.columns(5)
    
    
    with col1:
        mean_radius = st.number_input('Mean Radius')
        
    with col2:
        mean_texture = st.number_input('Mean Texture')
        
    with col3:
        mean_perimeter = st.number_input('Mean Perimeter')   
    
    with col4:
        mean_area = st.number_input('Mean Area')
        
    with col5:
        mean_smoothness = st.number_input('Mean Smoothness')
        
    with col1:
        mean_compactness = st.number_input('Mean Compactness')   
    
    with col2:
    	mean_concavity = st.number_input('Mean Concavity')
        
    with col3:
        mean_concave_points = st.number_input('Mean Concave Points')
        
    with col4:
        mean_symmetry = st.number_input('Mean Symmetry')   
    
    with col5:
        mean_fractal_dimension = st.number_input('Mean Fractal Dimension')
        
    with col1:
        radius_error = st.number_input('Radius Error')
        
    with col2:
        texture_error = st.number_input('Texture Error')   
    
    with col3:
        perimeter_error = st.number_input('Perimeter Error')
        
    with col4:
        area_error = st.number_input('Area Error')
        
    with col5:
        smoothness_error = st.number_input('Smoothness Error')   
    
    with col1:
        compactness_error = st.number_input('Compactness Error')
        
    with col2:
        concavity_error = st.number_input('Concavity Error')
        
    with col3:
        concave_points_error = st.number_input('Concave Points Error')   
    
    with col4:
        symmetry_error = st.number_input('Symmetry Error')
        
    with col5:
        fractal_dimension_error = st.number_input('Fractal Dimension Error')
        
    with col1:
        worst_radius = st.number_input('Worst Radius')   
    
    with col2:
        worst_texture = st.number_input('Worst Texture')
        
    with col3:
        worst_perimeter = st.number_input('Worst Perimeter')
        
    with col4:
        worst_area = st.number_input('Worst Area')
            
    with col5:
        worst_smoothness = st.number_input('Worst Smoothness')
            
    with col1:
        worst_compactness = st.number_input('Worst Compactness')   
            
    with col2:
        worst_concavity = st.number_input('Worst Concavity')
            
    with col3:
        worst_concave_points = st.number_input('Worst Concave Points')
            
    with col4:
        worst_symmetry = st.number_input('Worst Symmetry')   
        
    with col5:
        worst_fractal_dimension = st.number_input('Worst Fractal Dimension')
    
    
    # code for prediction
    
    breast_cancer_diagnosis = ''
    
    # creating a button for prediction
    if st.button('Breast Cancer Test Result'):
        breast_cancer_pred = breast_cancer_model.predict([[mean_radius, mean_texture, mean_perimeter, mean_area, mean_smoothness, mean_compactness, mean_concavity, mean_concave_points,
                                                           mean_symmetry, mean_fractal_dimension, radius_error, texture_error, perimeter_error, 
                                                           area_error, smoothness_error, compactness_error, concavity_error, concave_points_error, 
                                                           symmetry_error, fractal_dimension_error, worst_radius, worst_texture, worst_perimeter, worst_area,
                                                           worst_smoothness, worst_compactness, worst_concavity, worst_concave_points, worst_symmetry, worst_fractal_dimension]])
        
        if breast_cancer_pred[0] == 1:
            breast_cancer_diagnosis = 'The breast cancer is Benign'
        else:
            breast_cancer_diagnosis = 'The breast cancer is Malignant'
            

    st.success(breast_cancer_diagnosis)
  










    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
