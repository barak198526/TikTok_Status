from pathlib import Path  # Find the model from the app folder.
import joblib  # Open the saved model package.
import pandas as pd  # Build one row of video data.
import streamlit as st  # Draw the web page.

st.set_page_config(page_title="TikTok Video Classifier", layout="centered")  # Set the browser title.
st.title("TikTok Video Classifier")  # Show the title above the form.
st.write("Enter one video's engagement counts to predict whether it contains a claim or an opinion.")  # Guide the visitor.
st.caption("The model uses account status and engagement. It cannot check whether a statement is true.")  # Explain the prediction.

with st.form("video"):  # Send all four inputs together.
    status = st.radio("Account status", ["Unverified", "Verified"], horizontal=True)  # Choose the account type.
    left, middle, right = st.columns(3)  # Place the counts side by side.
    likes = left.number_input("Likes", min_value=0, step=1)  # Accept whole numbers from zero.
    shares = middle.number_input("Shares", min_value=0, step=1)  # Enter the total shares.
    comments = right.number_input("Comments", min_value=0, step=1)  # Enter the total comments.
    submitted = st.form_submit_button("Predict video status", type="primary")  # Run the prediction on click.

if submitted:  # Wait until the visitor sends the form.
    model_path = Path(__file__).resolve().parent / "models" / "tiktok_model.joblib"  # Locate the saved file.
    if not model_path.is_file():  # Check that the model reached the server.
        st.error("Add models/tiktok_model.joblib next to the app in your project.")  # Explain how to fix the path.
        st.stop()  # Wait for the correct file.
    package = joblib.load(model_path)  # Read the trusted model package saved in your notebook.
    inputs = {  # Match the column names used in training.
        "verified_status": int(status == "Verified"),  # Use 1 for verified and 0 for unverified.
        "video_like_count": likes,  # Save the likes.
        "video_share_count": shares,  # Save the shares.
        "video_comment_count": comments,  # Save the comments.
    }  # Finish one video record.
    if not isinstance(package, dict) or not {"model", "features", "threshold"}.issubset(package):  # Check the saved keys.
        st.error("Save a package with model, features and threshold from the notebook.")  # Explain the expected format.
        st.stop()  # Stop before reading missing values.
    model = package["model"]  # Use the trained pipeline, including its scaler.
    features = list(package["features"])  # Read the saved order of the columns.
    cutoff = float(package["threshold"])  # Read the decision threshold.
    if sorted(features) != sorted(inputs) or list(model.feature_names_in_) != features:  # Compare the model and form.
        st.error("Check the four feature names and their training order in the saved package.")  # Explain the mismatch.
        st.stop()  # Avoid sending the wrong inputs.
    if cutoff != 0.40 or set(model.classes_) != {"claim", "opinion"}:  # Check the chosen rule and labels.
        st.error("Use the claim and opinion model saved with a 0.40 threshold.")  # Identify the expected model.
        st.stop()  # Stop if the saved settings differ.

    video = pd.DataFrame([inputs], columns=features)  # Put the inputs in training order.
    scores = dict(zip(model.classes_, model.predict_proba(video)[0]))  # Match each probability to its label.
    is_claim = scores["claim"] >= cutoff  # Include a score of exactly 40% as a claim.
    st.subheader("Prediction: Claim" if is_claim else "Prediction: Opinion")  # Show the decision.
    st.caption(f"{status} · {likes:,} likes · {shares:,} shares · {comments:,} comments")  # Show the submitted values.
    for label in ["claim", "opinion"]:  # Draw one bar for each label.
        score = float(scores[label])  # Read the probability for this label.
        st.progress(score, text=f"{label.title()} probability · {score:.2%}")  # Show the bar and percentage.
    st.caption(f"Claim threshold: {cutoff:.0%}. The model uses the full score before rounding.")  # Explain the cutoff.
    if is_claim:  # Mark predicted claims for review.
        st.warning("Suggested action: Prioritize for human review.")  # Show the review suggestion.
    else:  # Handle predicted opinions.
        st.info("Suggested action: Keep in the standard review queue.")  # Show the lower priority.
