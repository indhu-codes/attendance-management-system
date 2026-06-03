import streamlit as st

st.title("📚 Attendance Management System")

students = []

n = st.number_input(
    "Enter Number of Students",
    min_value=1,
    step=1
)

for i in range(n):
    st.subheader(f"Student {i+1}")

    name = st.text_input(
        f"Student Name {i+1}",
        key=f"name{i}"
    )

    rollno = st.text_input(
        f"Roll Number {i+1}",
        key=f"roll{i}"
    )

    date = st.text_input(
        f"Date (DD-MM-YYYY) {i+1}",
        key=f"date{i}"
    )

    attendance = st.selectbox(
        f"Attendance {i+1}",
        ["Present", "Absent"],
        key=f"att{i}"
    )

    if name and rollno and date:
        students.append([name, rollno, date, attendance])

if st.button("Generate Report"):

    present_count = 0
    absent_count = 0

    for student in students:
        if student[3] == "Present":
            present_count += 1
        else:
            absent_count += 1

    st.header("Attendance Report")

    for student in students:
        st.write("Name:", student[0])
        st.write("Roll No:", student[1])
        st.write("Date:", student[2])
        st.write("Attendance:", student[3])
        st.write("----------------------")

    st.header("Summary")

    st.write("Total Students:", len(students))
    st.write("Present:", present_count)
    st.write("Absent:", absent_count)

    search_date = st.text_input(
        "Enter Date to View Attendance",
        key="search_date"
    )

    if search_date:

        present_students = []
        absent_students = []

        for student in students:
            if student[2] == search_date:

                if student[3] == "Present":
                    present_students.append(student[0])
                else:
                    absent_students.append(student[0])

        st.subheader("Date Wise Report")
        st.write("Date:", search_date)

        st.write("Present Students")
        if present_students:
            for name in present_students:
                st.write("✅", name)
        else:
            st.write("No Present Students")

        st.write("Absent Students")
        if absent_students:
            for name in absent_students:
                st.write("❌", name)
        else:
            st.write("No Absent Students")

        total = len(present_students) + len(absent_students)

        if total > 0:
            percentage = (len(present_students) / total) * 100
            st.write(
                "Attendance Percentage:",
                round(percentage, 2),
                "%"
            )

    search_roll = st.text_input(
        "Enter Roll Number to Search",
        key="search_roll"
    )

    if search_roll:

        found = False

        for student in students:

            if student[1] == search_roll:

                st.subheader("Student Details")
                st.write("Name:", student[0])
                st.write("Roll No:", student[1])
                st.write("Date:", student[2])
                st.write("Attendance:", student[3])

                found = True

        if not found:
            st.error("Student Record Not Found")
