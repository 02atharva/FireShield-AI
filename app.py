import streamlit as st
import pandas as pd
import plotly.express as px
import tempfile
import cv2

from pathlib import Path
from detector import detect_image, detect_video
from database import create_table, save_detection, get_history


st.set_page_config(
    page_title="FireShield AI",
    page_icon="🔥",
    layout="wide"
)

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #171A1D;
    color: #E8E9E7;
    font-family: "Segoe UI", sans-serif;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #252A30;
    border-right: 1px solid #383E45;
}

[data-testid="stSidebar"] h1 {
    color: #F5B82E;
    font-size: 27px;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #D1D5DB;
}

/* Headings */
h1 {
    color: #F5B82E !important;
    font-weight: 700;
}

h2, h3 {
    color: #E8E9E7 !important;
    font-weight: 600;
}

/* Paragraphs */
p, label {
    color: #D1D5DB;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #252A30;
    border: 1px solid #383E45;
    border-left: 4px solid #F5B82E;
    padding: 18px;
    border-radius: 9px;
}

[data-testid="stMetricLabel"] {
    color: #B8BEC5 !important;
}

[data-testid="stMetricValue"] {
    color: #F5B82E !important;
    font-weight: 700;
}

/* Buttons */
.stButton > button {
    background-color: #F5B82E;
    color: #171A1D;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #FFD166;
    color: #171A1D;
    border: none;
}

/* Upload section */
[data-testid="stFileUploader"] {
    background-color: #252A30;
    border: 1px dashed #737B84;
    border-radius: 9px;
    padding: 12px;
}

/* Input fields */
.stSlider, [data-baseweb="select"] {
    color: #E8E9E7;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #383E45;
    border-radius: 8px;
}

/* Dividers */
hr {
    border-color: #383E45;
}

/* Info and warning messages */
[data-testid="stAlert"] {
    border-radius: 8px;
}

/* Download buttons */
.stDownloadButton > button {
    background-color: #252A30;
    color: #F5B82E;
    border: 1px solid #F5B82E;
    border-radius: 6px;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background-color: #F5B82E;
    color: #171A1D;
}

/* Sidebar radio navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: transparent;
    padding: 8px;
    border-radius: 6px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #383E45;
}

</style>
""", unsafe_allow_html=True)


create_table()

st.sidebar.title("FIRESHIELD")
st.sidebar.caption("INDUSTRIAL SAFETY SYSTEM")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Image Detection",
        "Video Detection",
        "Detection History",
        "About Project"
    ]
)


def load_history():
    records = get_history()

    columns = [
        "ID",
        "File Name",
        "Detection Type",
        "Total Detections",
        "Confidence Threshold",
        "Detection Time"
    ]

    return pd.DataFrame(records, columns=columns)


if page == "Dashboard":

    st.title("FireShield AI")
    st.caption("FIRE & SMOKE MONITORING | DEEP LEARNING SYSTEM")
    st.markdown("---")

    df = load_history()

    if df.empty:

        st.info("No detection records available. Start by uploading an image or video.")

    else:

        total_sessions = len(df)
        total_objects = int(df["Total Detections"].sum())

        image_sessions = int(
            (df["Detection Type"] == "Image").sum()
        )

        video_sessions = int(
            (df["Detection Type"] == "Video").sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Detection Sessions", total_sessions)
        col2.metric("Objects Detected", total_objects)
        col3.metric("Image Sessions", image_sessions)
        col4.metric("Video Sessions", video_sessions)

        st.subheader("Detection Activity")

        chart1, chart2 = st.columns(2)

        with chart1:

            activity = df["Detection Type"].value_counts().reset_index()
            activity.columns = ["Detection Type", "Sessions"]

            fig = px.pie(
                activity,
                names="Detection Type",
                values="Sessions",
                title="Image and Video Sessions",
                hole=0.4
            )

            st.plotly_chart(fig, use_container_width=True)

        with chart2:

            fig = px.bar(
                activity,
                x="Detection Type",
                y="Sessions",
                title="Sessions by Detection Type",
                color="Detection Type"
            )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Recent Detection Records")

        st.dataframe(
            df.head(5),
            use_container_width=True,
            hide_index=True
        )


elif page == "Image Detection":

    st.title("Image Detection")
    st.write("Upload an image to identify fire and smoke.")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    confidence = st.slider(
        "Confidence Threshold",
        0.10,
        0.90,
        0.25,
        0.05
    )

    if uploaded_file:

        st.image(
            uploaded_file,
            caption="Uploaded Image",
            use_container_width=True
        )

        if st.button("Detect Fire and Smoke"):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=Path(uploaded_file.name).suffix
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                image_path = temp_file.name

            with st.spinner("Analysing image..."):

                annotated_image, detections = detect_image(
                    image_path,
                    confidence
                )

            save_detection(
                uploaded_file.name,
                "Image",
                len(detections),
                confidence
            )

            fire_count = sum(
                1 for item in detections
                if item["class"].lower() == "fire"
            )

            smoke_count = sum(
                1 for item in detections
                if item["class"].lower() == "smoke"
            )

            average_confidence = (
                round(
                    sum(item["confidence"] for item in detections)
                    / len(detections),
                    2
                )
                if detections else 0
            )

            st.subheader("Detection Results")

            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    cv2.cvtColor(
                        annotated_image,
                        cv2.COLOR_BGR2RGB
                    ),
                    caption="Detected Image",
                    use_container_width=True
                )

            with col2:

                st.metric("Total Detections", len(detections))
                st.metric("Fire Detected", fire_count)
                st.metric("Smoke Detected", smoke_count)
                st.metric("Average Confidence", f"{average_confidence}%")

                success, encoded_image = cv2.imencode(
                    ".jpg",
                    annotated_image
                )

                if success:
                    st.download_button(
                        "Download Annotated Image",
                        data=encoded_image.tobytes(),
                        file_name="fireshield_detection.jpg",
                        mime="image/jpeg"
                    )

            if detections:

                st.subheader("Detection Details")

                st.dataframe(
                    pd.DataFrame(detections),
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.warning("No fire or smoke detected in this image.")



elif page == "Video Detection":

    import subprocess
    import imageio_ffmpeg

    st.title("Video Detection")
    st.write("Upload a video to analyse fire and smoke frame by frame.")

    uploaded_video = st.file_uploader(
        "Choose a video",
        type=["mp4", "avi", "mov"]
    )

    confidence = st.slider(
        "Detection Confidence",
        0.10,
        0.90,
        0.25,
        0.05
    )

    if uploaded_video:

        st.video(uploaded_video)

        if st.button("Analyse Video"):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=Path(uploaded_video.name).suffix
            ) as temp_file:

                temp_file.write(uploaded_video.getvalue())
                video_path = temp_file.name

            try:
                with st.spinner("Processing video. Please wait..."):

                    (
                        output_path,
                        total_detections,
                        fire_count,
                        smoke_count,
                        average_confidence
                    ) = detect_video(video_path, confidence)

                    converted_path = str(
                        Path(output_path).with_name("fireshield_h264.mp4")
                    )

                    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

                    subprocess.run(
                        [
                            ffmpeg_exe,
                            "-y",
                            "-i", output_path,
                            "-c:v", "libx264",
                            "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart",
                            "-an",
                            converted_path
                        ],
                        check=True,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.PIPE
                    )

                st.success("Video analysis completed successfully!")

                st.subheader("Detected Video")
                st.video(Path(converted_path).read_bytes())

                save_detection(
                    uploaded_video.name,
                    "Video",
                    total_detections,
                    confidence
                )

                st.subheader("Video Detection Results")

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("Total Detections", total_detections)
                col2.metric("Fire Detections", fire_count)
                col3.metric("Smoke Detections", smoke_count)
                col4.metric("Average Confidence", f"{average_confidence}%")

                st.download_button(
                    "Download Processed Video",
                    data=Path(converted_path).read_bytes(),
                    file_name="fireshield_detected_video.mp4",
                    mime="video/mp4"
                )

                st.caption(
                    "Video counts represent detections across processed frames, "
                    "not unique objects."
                )

            except Exception as e:
                st.error(f"Video processing failed: {e}")

elif page == "Detection History":

    st.title("Detection History")
    st.write("View previously completed detection sessions.")

    df = load_history()

    if df.empty:

        st.info("No detection history available yet.")

    else:

        display_df = df.copy()

        display_df["Confidence Threshold"] = (
            display_df["Confidence Threshold"] * 100
        ).round(0).astype(int).astype(str) + "%"

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download History as CSV",
            data=csv_data,
            file_name="fireshield_detection_history.csv",
            mime="text/csv"
        )


elif page == "About Project":

    st.title("About FireShield AI")

    st.write("""
    FireShield AI is a deep learning based fire and smoke detection
    application developed using the YOLO11n object detection model.

    The system analyses uploaded images and videos to identify
    possible fire and smoke regions.
    """)

    st.subheader("Project Information")

    st.write("**Model:** YOLO11n")
    st.write("**Dataset:** D-Fire")
    st.write("**Classes:** Fire and Smoke")
    st.write("**Frontend:** Streamlit")
    st.write("**Database:** SQLite")
    st.write("**Image Processing:** OpenCV")

    st.subheader("Test Dataset Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Precision", "73.70%")
    col2.metric("Recall", "66.56%")
    col3.metric("mAP50", "73.67%")
    col4.metric("mAP50-95", "42.00%")

    st.info("""
    These results are from the held-out test dataset.
    Four images with invalid annotations were excluded from evaluation.
    """)

    st.warning("""
    FireShield AI is an academic demonstration project.
    It should not be used as a replacement for certified fire alarm
    or fire safety systems.
    """)
