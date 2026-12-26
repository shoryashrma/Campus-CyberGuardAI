import pyodbc
connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=CampusCyberGuardLab;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)
def get_connection():
    connection = pyodbc.connect(connection_string)
    return connection


# Function to save notice and prediction
def save_notice(message, prediction, routine_probability,
                review_probability, explanation):

    # Establish database connection
    connection = get_connection()

    # Create cursor
    cursor = connection.cursor()

    try:
        # Insert notice into NoticeReview
        cursor.execute("""
            INSERT INTO NoticeReview
            (NoticeText, CleanText, SourceChannel, ReviewStatus,
             ReviewerNotes)
            OUTPUT INSERTED.NoticeID
            VALUES (?, ?, ?, ?, ?)
        """,
        message,
        message.lower().strip(),
        "API",
        "Pending",
        explanation)

        # Get newly generated NoticeID
        notice_id = cursor.fetchone()[0]

        # Insert ML prediction
        cursor.execute("""
            INSERT INTO ModelPrediction
            (NoticeID, ModelName, ModelVersion, PredictedLabel,
             RoutineProbability, ReviewProbability, Threshold)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        notice_id,
        "Logistic Regression",
        "1.0",
        prediction,
        routine_probability,
        review_probability,
        0.50)

        # Save database changes
        connection.commit()

        # Return generated notice ID
        return notice_id

    except Exception:
        # Undo changes if something fails
        connection.rollback()
        raise

    finally:
        # Close cursor and connection
        cursor.close()
        connection.close()


# Function to retrieve all notices
def get_notices():

    # Connect to database
    connection = get_connection()

    # Create cursor
    cursor = connection.cursor()

    # Retrieve notices and predictions
    cursor.execute("""
        SELECT
            N.NoticeID,
            N.NoticeText,
            P.PredictedLabel,
            P.ReviewProbability,
            N.ReviewStatus
        FROM NoticeReview N
        LEFT JOIN ModelPrediction P
        ON N.NoticeID = P.NoticeID
        ORDER BY N.NoticeID DESC
    """)

    # Fetch all records
    records = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()

    # Return records
    return records