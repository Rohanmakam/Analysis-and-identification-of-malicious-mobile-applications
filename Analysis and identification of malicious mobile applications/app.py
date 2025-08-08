import streamlit as st
import pickle
import numpy as np 

#load models
svc_model = pickle.load(open('svc.pkl', 'rb'))
random_forest_model = pickle.load(open('random_forest.pkl', 'rb'))
gradient_boosting_model= pickle.load(open('gradient_boosting.pkl', 'rb'))


#Login page
def login():
    st.title('Login page')
    username = st.text_input("Username", "")
    password = st.text_input("Password", "", type = "password")

    if st.button('Login'):
        if username == "Admin" and password == '123':
            st.session_state['logged_in'] = True
            st.success("Logged in successfully!")
        
        else:
            st.error("Invalid Credentials")


#Home page
def home():
    st.title("Welcome to the Malicious Mobile Application Predictor")

    st.header("What Are Malicious Mobile Applications?")
    st.write("""
    Malicious mobile applications (malware) are designed to harm or exploit devices, networks, or users. They can steal personal information, damage data, or compromise device security. 
    Some common types of mobile malware include:
    - **Spyware**: Monitors user activity and collects personal information without consent.
    - **Adware**: Generates revenue through in-app advertisements, often disrupting user experience.
    - **Ransomware**: Locks or encrypts files and demands payment for access.
    - **Trojan**: Disguised as a legitimate application but performs harmful actions in the background.
    """)

    st.header("Why is it Important to Identify Malware?")
    st.write("""
    Identifying and preventing malware is crucial for protecting sensitive information, ensuring device performance, and maintaining user privacy. Malware can lead to:
    - **Financial Loss**: Unauthorized transactions and identity theft can result in significant financial damage.
    - **Data Breaches**: Compromised personal or corporate data can lead to legal and reputational issues.
    - **Device Malfunction**: Malware can slow down devices, drain battery life, and cause frequent crashes.
    """)

    st.header("How Does Our Prediction Model Work?")
    st.write("""
    Our application utilizes machine learning models to analyze various features of mobile applications and predict whether they are malicious. By inputting specific characteristics of an application, users can receive a quick assessment of its safety.
    
    The models trained include:
    - **Support Vector Machine (SVC)**: Effective for high-dimensional spaces and useful for classification tasks.
    - **Random Forest**: An ensemble method that reduces overfitting and improves accuracy by combining multiple decision trees.

    The application uses top features known to indicate potential malware, such as permissions requested by the application and behavior patterns.
    """)

    st.header("Best Practices for Mobile Security")
    st.write("""
    To protect yourself from malicious applications, consider the following best practices:
    - **Download Apps from Trusted Sources**: Always use official app stores like Google Play or Apple App Store.
    - **Check App Permissions**: Review the permissions requested by applications and avoid granting unnecessary access.
    - **Keep Your Device Updated**: Regular updates often include security patches that protect against vulnerabilities.
    - **Use Antivirus Software**: Reliable security software can help detect and remove malware.
    - **Read Reviews and Ratings**: Check user feedback before downloading apps to identify potential issues.

    By following these practices, you can significantly reduce the risk of encountering malicious applications on your mobile device.
    """)

    st.write("Feel free to navigate to the Prediction page to assess the safety of specific applications!")


def predict():
    st.title("Malicious Mobile Application Prediction")

    #Dropdown for model
    model_option = st.selectbox("Select Model", ['SVC', "Random Forest", "Gradient boosting"])
    
    # Input for top features
    # Create two columns
    col1, col2 = st.columns(2)

    with col1:
        # Input for top features in col1
        features = {
            'RECEIVE_BOOT_COMPLETED': st.selectbox("RECEIVE_BOOT_COMPLETED", ["No", "Yes"]),
            'Ljava/net/URL;->openConnection': st.selectbox("Ljava/net/URL;->openConnection", ["No", "Yes"]),
            'GET_TASKS': st.selectbox("GET_TASKS", ["No", "Yes"]),
            'WAKE_LOCK': st.selectbox("WAKE_LOCK", ["No", "Yes"]),
            'KILL_BACKGROUND_PROCESSES': st.selectbox("KILL_BACKGROUND_PROCESSES", ["No", "Yes"]),
        }

    with col2:
        # Input for top features in col2
        features.update({
            'Landroid/location/LocationManager;->getLastKnownLocation': st.selectbox("Landroid/location/LocationManager;->getLastKnownLocation", ["No", "Yes"]),
            'Ljava/lang/System;->loadLibrary': st.selectbox("Ljava/lang/System;->loadLibrary", ["No", "Yes"]),
            'SYSTEM_ALERT_WINDOW': st.selectbox("SYSTEM_ALERT_WINDOW", ["No", "Yes"]),
            'Ldalvik/system/DexClassLoader;->loadClass': st.selectbox("Ldalvik/system/DexClassLoader;->loadClass", ["No", "Yes"]),
            'READ_PHONE_STATE': st.selectbox("READ_PHONE_STATE", ["No", "Yes"]),
        })

    # Convert feature inputs to binary
    feature_values = np.array([1 if v == "Yes" else 0 for v in features.values()]).reshape(1, -1)

    # Prediction button
    if st.button("Predict"):
        if model_option == "SVC":
            prediction = svc_model.predict(feature_values)

       elif: model_option == "Gradient_boosting": 
             prediction = gradient_boosting_model.predict(feature_values)


        else:
            prediction = random_forest_model.predict(feature_values)

        # Display result
        if prediction[0] == 'malware':
            st.error("Your mobile is affected!", icon="🚨")
        else:
            st.success("Your phone is safe!", icon="✅")

# Main function to route pages
def main():
    if 'logged_in' not in st.session_state:
        login()
    else:
        st.sidebar.title("Navigation")
        page = st.sidebar.radio("Select a page:", ["Home", "Predict"])
        
        if page == "Home":
            home()
        elif page == "Predict":
            predict()

if __name__ == "__main__":
    main()