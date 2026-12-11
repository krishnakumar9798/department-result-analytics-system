import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import database as db

# Page Configuration
st.set_page_config(
    page_title="Department Result Analytics System",
    page_icon="🎓",
    layout="wide"
)

# Initialize Database
db.init_db()

# Helper Function: Seed Sample Data for Demonstration
def load_sample_data():
    sample_records = [
        ("CS2501", "Aarav Sharma", "2025-2027", 1, "CS101", "Data Structures", 4, 26, 62),
        ("CS2502", "Priya Verma", "2025-2027", 1, "CS101", "Data Structures", 4, 28, 65),
        ("CS2503", "Rohan Das", "2025-2027", 1, "CS101", "Data Structures", 4, 15, 21),
        ("CS2504", "Sneha Gupta", "2025-2027", 1, "CS101", "Data Structures", 4, 22, 54),
        ("CS2501", "Aarav Sharma", "2025-2027", 1, "CS102", "Database Systems", 4, 24, 58),
        ("CS2502", "Priya Verma", "2025-2027", 1, "CS102", "Database Systems", 4, 29, 66),
        ("CS2503", "Rohan Das", "2025-2027", 1, "CS102", "Database Systems", 4, 18, 35),
        ("CS2504", "Sneha Gupta", "2025-2027", 1, "CS102", "Database Systems", 4, 25, 49),
        ("CS2501", "Aarav Sharma", "2025-2027", 2, "CS201", "Operating Systems", 4, 27, 60),
        ("CS2502", "Priya Verma", "2025-2027", 2, "CS201", "Operating Systems", 4, 28, 63),
        ("CS2503", "Rohan Das", "2025-2027", 2, "CS201", "Operating Systems", 4, 20, 42),
        ("CS2504", "Sneha Gupta", "2025-2027", 2, "CS201", "Operating Systems", 4, 21, 50),
    ]
    for rec in sample_records:
        db.insert_or_update_result(*rec)

# Helper Function: Generate Printable HTML Mark Sheet
def generate_marksheet_html(student_name, roll_no, batch, cgpa, sem_summary, course_df, scope_label):
    issued_date = datetime.now().strftime("%d %b %Y")
    overall_result = "PASS" if (course_df["status"] == "Fail").sum() == 0 else "PROMOTED WITH BACKLOG"

    course_rows = ""
    for _, row in course_df.iterrows():
        status_color = "#15803d" if row["status"] == "Pass" else "#b91c1c"
        course_rows += f"""
        <tr>
            <td>Sem {row['semester']}</td>
            <td>{row['course_code']}</td>
            <td style="text-align:left;">{row['course_name']}</td>
            <td>{row['credits']}</td>
            <td>{row['internal_marks']}</td>
            <td>{row['external_marks']}</td>
            <td><strong>{row['total_marks']}</strong></td>
            <td><strong>{row['grade']}</strong></td>
            <td style="color:{status_color}; font-weight:bold;">{row['status']}</td>
        </tr>
        """

    sem_rows = ""
    for _, srow in sem_summary.iterrows():
        sem_rows += f"""
        <tr>
            <td>Semester {int(srow['semester'])}</td>
            <td>{int(srow['Total Credits'])}</td>
            <td>{int(srow['Earned Credit Points'])}</td>
            <td><strong>{srow['SGPA']:.2f}</strong></td>
            <td>{int(srow['Backlogs'])}</td>
        </tr>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Mark Sheet - {roll_no}</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; color: #1f2937; }}
            .sheet {{ max-width: 850px; margin: auto; border: 2px solid #1e3a8a; padding: 30px; }}
            .header {{ text-align: center; border-bottom: 2px solid #1e3a8a; padding-bottom: 15px; margin-bottom: 20px; }}
            .header h1 {{ margin: 0; color: #1e3a8a; font-size: 22px; text-transform: uppercase; }}
            .header p {{ margin: 5px 0 0; font-size: 14px; color: #4b5563; }}
            .info-grid {{ width: 100%; margin-bottom: 20px; font-size: 14px; }}
            .info-grid td {{ padding: 6px 4px; }}
            table.marks {{ width: 100%; border-collapse: collapse; margin-bottom: 20px; font-size: 13px; }}
            table.marks th, table.marks td {{ border: 1px solid #cbd5e1; padding: 8px; text-align: center; }}
            table.marks th {{ background-color: #1e3a8a; color: white; }}
            .summary-box {{ display: flex; justify-content: space-between; background: #f1f5f9; padding: 12px 16px; border-radius: 4px; font-size: 14px; margin-bottom: 30px; }}
            .footer {{ display: flex; justify-content: space-between; margin-top: 50px; font-size: 13px; }}
            .sig {{ border-top: 1px solid #374151; padding-top: 5px; width: 180px; text-align: center; }}
            @media print {{ body {{ margin: 0; }} .no-print {{ display: none; }} }}
        </style>
    </head>
    <body>
        <div class="no-print" style="text-align:right; max-width:850px; margin: 0 auto 10px;">
            <button onclick="window.print()" style="padding:8px 16px; background:#1e3a8a; color:white; border:none; border-radius:4px; cursor:pointer;">
                🖨️ Print / Save as PDF
            </button>
        </div>
        <div class="sheet">
            <div class="header">
                <h1>Department of Computer Science</h1>
                <p>Statement of Grades &amp; Academic Mark Sheet ({scope_label})</p>
            </div>
            <table class="info-grid">
                <tr>
                    <td><strong>Student Name:</strong> {student_name}</td>
                    <td><strong>Roll Number:</strong> {roll_no}</td>
                </tr>
                <tr>
                    <td><strong>Academic Batch:</strong> {batch}</td>
                    <td><strong>Date of Issue:</strong> {issued_date}</td>
                </tr>
            </table>

            <table class="marks">
                <thead>
                    <tr>
                        <th>Sem</th>
                        <th>Code</th>
                        <th style="text-align:left;">Course Title</th>
                        <th>Credits</th>
                        <th>Internal</th>
                        <th>External</th>
                        <th>Total</th>
                        <th>Grade</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {course_rows}
                </tbody>
            </table>

            <h4 style="margin-bottom:8px; color:#1e3a8a;">Semester-wise GPA Breakdown</h4>
            <table class="marks">
                <thead>
                    <tr>
                        <th>Semester</th>
                        <th>Total Credits</th>
                        <th>Earned Credit Points</th>
                        <th>SGPA</th>
                        <th>Backlogs</th>
                    </tr>
                </thead>
                <tbody>
                    {sem_rows}
                </tbody>
            </table>

            <div class="summary-box">
                <div><strong>Cumulative GPA (CGPA):</strong> {cgpa:.2f} / 10.00</div>
                <div><strong>Overall Status:</strong> {overall_result}</div>
            </div>

            <div class="footer">
                <div class="sig">Examination Coordinator</div>
                <div class="sig">Head of Department</div>
            </div>
        </div>
    </body>
    </html>
    """

# Sidebar Navigation
st.sidebar.title("🎓 Dept. Result Portal")
menu = st.sidebar.radio(
    "Navigation",
    [
        "📊 Statistical Insights",
        "➕ Add / Upload Results",
        "📜 Student SGPA & CGPA",
        "🗂️ Manage Records"
    ]
)

st.sidebar.markdown("---")
if st.sidebar.button("Load Sample Department Data"):
    load_sample_data()
    st.sidebar.success("Sample records loaded!")

df = db.fetch_all_results()

# ==========================================
# 1. STATISTICAL INSIGHTS DASHBOARD
# ==========================================
if menu == "📊 Statistical Insights":
    st.title("📊 Department Academic Statistical Insights")
    
    if df.empty:
        st.info("No records found. Add results or click **Load Sample Department Data** in the sidebar.")
    else:
        col_f1, col_f2, col_f3 = st.columns(3)
        with col_f1:
            batches = ["All"] + sorted(df["batch"].unique().tolist())
            selected_batch = st.selectbox("Filter by Batch", batches)
        with col_f2:
            semesters = ["All"] + sorted(df["semester"].unique().tolist())
            selected_sem = st.selectbox("Filter by Semester", semesters)
        with col_f3:
            courses = ["All"] + sorted(df["course_code"].unique().tolist())
            selected_course = st.selectbox("Filter by Course", courses)

        filtered_df = df.copy()
        if selected_batch != "All":
            filtered_df = filtered_df[filtered_df["batch"] == selected_batch]
        if selected_sem != "All":
            filtered_df = filtered_df[filtered_df["semester"] == selected_sem]
        if selected_course != "All":
            filtered_df = filtered_df[filtered_df["course_code"] == selected_course]

        if filtered_df.empty:
            st.warning("No data matches the selected filter criteria.")
        else:
            total_students = filtered_df["roll_no"].nunique()
            pass_count = len(filtered_df[filtered_df["status"] == "Pass"])
            pass_percentage = (pass_count / len(filtered_df)) * 100
            mean_marks = filtered_df["total_marks"].mean()
            median_marks = filtered_df["total_marks"].median()
            std_dev = filtered_df["total_marks"].std() if len(filtered_df) > 1 else 0.0

            kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
            kpi1.metric("Unique Students", total_students)
            kpi2.metric("Pass Rate", f"{pass_percentage:.1f}%")
            kpi3.metric("Mean Marks", f"{mean_marks:.2f}")
            kpi4.metric("Median Marks", f"{median_marks:.2f}")
            kpi5.metric("Std. Deviation", f"{std_dev:.2f}")

            st.markdown("---")

            c1, c2 = st.columns(2)
            with c1:
                st.subheader("Grade Distribution")
                grade_order = ["O", "A+", "A", "B+", "B", "C", "F"]
                grade_counts = filtered_df["grade"].value_counts().reindex(grade_order, fill_value=0).reset_index()
                grade_counts.columns = ["Grade", "Count"]
                fig_grade = px.bar(
                    grade_counts, x="Grade", y="Count", color="Grade",
                    text_auto=True, title="Student Count per Grade"
                )
                st.plotly_chart(fig_grade, use_container_width=True)

            with c2:
                st.subheader("Course-wise Marks Distribution (Box Plot)")
                fig_box = px.box(
                    filtered_df, x="course_code", y="total_marks", color="course_code",
                    points="all", hover_data=["student_name", "grade"],
                    title="Spread, Median & Outliers by Course"
                )
                st.plotly_chart(fig_box, use_container_width=True)

            c3, c4 = st.columns(2)
            with c3:
                st.subheader("Internal vs. External Marks Correlation")
                fig_scatter = px.scatter(
                    filtered_df, x="internal_marks", y="external_marks",
                    color="status", hover_data=["roll_no", "student_name", "course_code"],
                    title="Internal vs. External Assessment Scatter"
                )
                st.plotly_chart(fig_scatter, use_container_width=True)

            with c4:
                st.subheader("Semester-wise Average Performance Trend")
                sem_trend = df.groupby("semester", as_index=False)["total_marks"].mean()
                fig_line = px.line(
                    sem_trend, x="semester", y="total_marks", markers=True,
                    title="Mean Marks Across Semesters"
                )
                fig_line.update_xaxes(dtick=1)
                st.plotly_chart(fig_line, use_container_width=True)

            st.subheader("📋 Course-wise Statistical Summary")
            course_stats = filtered_df.groupby(["semester", "course_code", "course_name"]).agg(
                Appeared=("roll_no", "count"),
                Passed=("status", lambda x: (x == "Pass").sum()),
                Mean=("total_marks", "mean"),
                Median=("total_marks", "median"),
                Std_Dev=("total_marks", "std"),
                Max_Marks=("total_marks", "max"),
                Min_Marks=("total_marks", "min")
            ).reset_index()
            course_stats["Pass_%"] = ((course_stats["Passed"] / course_stats["Appeared"]) * 100).round(2)
            course_stats[["Mean", "Median", "Std_Dev"]] = course_stats[["Mean", "Median", "Std_Dev"]].fillna(0).round(2)
            st.dataframe(course_stats, use_container_width=True)

            backlogs = filtered_df[filtered_df["status"] == "Fail"]
            if not backlogs.empty:
                st.subheader("⚠️ Students Requiring Academic Intervention (Backlogs)")
                st.dataframe(
                    backlogs[["roll_no", "student_name", "semester", "course_code", "course_name", "total_marks", "grade"]],
                    use_container_width=True
                )

# ==========================================
# 2. ADD / UPLOAD RESULTS
# ==========================================
elif menu == "➕ Add / Upload Results":
    st.title("➕ Record & Bulk Upload Results")
    tab1, tab2 = st.tabs(["Manual Single Entry", "Bulk CSV / Excel Upload"])

    with tab1:
        with st.form("single_entry_form", clear_on_submit=True):
            col1, col2, col3 = st.columns(3)
            with col1:
                roll_no = st.text_input("Roll Number *", placeholder="e.g., CS2501")
                semester = st.number_input("Semester *", min_value=1, max_value=10, value=1)
                credits = st.number_input("Course Credits *", min_value=1, max_value=10, value=4)
            with col2:
                student_name = st.text_input("Student Name *", placeholder="e.g., Aarav Sharma")
                course_code = st.text_input("Course Code *", placeholder="e.g., CS101")
                internal_marks = st.number_input("Internal Marks (Max 30) *", min_value=0.0, max_value=30.0, value=20.0)
            with col3:
                batch = st.text_input("Batch *", placeholder="e.g., 2025-2027")
                course_name = st.text_input("Course Title *", placeholder="e.g., Data Structures")
                external_marks = st.number_input("External Marks (Max 70) *", min_value=0.0, max_value=70.0, value=50.0)

            submitted = st.form_submit_button("Save Result")
            if submitted:
                if not all([roll_no, student_name, batch, course_code, course_name]):
                    st.error("Please fill in all required fields.")
                else:
                    db.insert_or_update_result(
                        roll_no, student_name, batch, semester,
                        course_code, course_name, credits, internal_marks, external_marks
                    )
                    st.success(f"Saved result for {student_name} ({roll_no}) in {course_code}.")

    with tab2:
        st.markdown("""
        Upload a **CSV** or **Excel (`.xlsx`)** file containing the following exact columns:
        `roll_no`, `student_name`, `batch`, `semester`, `course_code`, `course_name`, `credits`, `internal_marks`, `external_marks`
        """)
        
        template_df = pd.DataFrame([{
            "roll_no": "CS2505", "student_name": "Ananya Roy", "batch": "2025-2027",
            "semester": 1, "course_code": "CS101", "course_name": "Data Structures",
            "credits": 4, "internal_marks": 25, "external_marks": 60
        }])
        st.download_button(
            "⬇️ Download CSV Template",
            data=template_df.to_csv(index=False).encode("utf-8"),
            file_name="result_upload_template.csv",
            mime="text/csv"
        )

        uploaded_file = st.file_uploader("Choose CSV or Excel file", type=["csv", "xlsx"])
        if uploaded_file:
            try:
                upload_df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
                st.dataframe(upload_df.head(), use_container_width=True)
                if st.button("Import All Records to Database"):
                    db.bulk_insert_dataframe(upload_df)
                    st.success(f"Successfully imported {len(upload_df)} records!")
            except Exception as e:
                st.error(f"Error processing file: {e}")

# ==========================================
# 3. STUDENT TRANSCRIPT (SGPA & CGPA)
# ==========================================
elif menu == "📜 Student SGPA & CGPA":
    st.title("📜 Student Semester & Cumulative GPA Report")
    
    if df.empty:
        st.info("No records available.")
    else:
        col_s1, col_s2 = st.columns(2)
        with col_s1:
            student_list = sorted(df["roll_no"].unique().tolist())
            selected_roll = st.selectbox("Select Student Roll Number", student_list)
        
        stu_all_df = df[df["roll_no"] == selected_roll].copy()
        stu_all_df["credit_points"] = stu_all_df["credits"] * stu_all_df["grade_point"]

        with col_s2:
            avail_sems = ["All Semesters (Cumulative)"] + [f"Semester {s}" for s in sorted(stu_all_df["semester"].unique().tolist())]
            selected_scope = st.selectbox("Mark Sheet Scope", avail_sems)

        if selected_scope == "All Semesters (Cumulative)":
            stu_df = stu_all_df.copy()
        else:
            sem_num = int(selected_scope.split(" ")[1])
            stu_df = stu_all_df[stu_all_df["semester"] == sem_num].copy()
        
        student_name = stu_all_df["student_name"].iloc[0]
        batch = stu_all_df["batch"].iloc[0]
        
        # Overall CGPA across all recorded semesters
        total_credits = stu_all_df["credits"].sum()
        total_credit_points = stu_all_df["credit_points"].sum()
        cgpa = round(total_credit_points / total_credits, 2) if total_credits > 0 else 0.0

        st.subheader(f"Student: {student_name} | Roll No: {selected_roll} | Batch: {batch}")
        st.metric("Cumulative GPA (CGPA)", f"{cgpa:.2f} / 10.00")

        # Semester-wise SGPA Breakdown
        sem_summary = stu_df.groupby("semester", as_index=False).apply(
            lambda g: pd.Series({
                "semester": g["semester"].iloc[0],
                "Total Credits": g["credits"].sum(),
                "Earned Credit Points": g["credit_points"].sum(),
                "SGPA": round(g["credit_points"].sum() / g["credits"].sum(), 2),
                "Backlogs": (g["status"] == "Fail").sum()
            }),
            include_groups=False
        ).reset_index(drop=True)

        st.markdown("### Semester-wise SGPA Summary")
        st.table(sem_summary)

        st.markdown("### Detailed Course Marks")
        display_cols = ["semester", "course_code", "course_name", "credits", "internal_marks", "external_marks", "total_marks", "grade", "status"]
        st.dataframe(stu_df[display_cols], use_container_width=True)

        # Export / Download Mark Sheet Buttons
        st.markdown("### 📥 Export Student Mark Sheet")
        marksheet_html = generate_marksheet_html(
            student_name, selected_roll, batch, cgpa, sem_summary, stu_df, selected_scope
        )
        
        dl1, dl2 = st.columns(2)
        with dl1:
            st.download_button(
                label="📄 Download Printable Mark Sheet (HTML / Save as PDF)",
                data=marksheet_html.encode("utf-8"),
                file_name=f"{selected_roll}_{student_name.replace(' ', '_')}_Marksheet.html",
                mime="text/html"
            )
        with dl2:
            st.download_button(
                label="📊 Download Mark Sheet Data (CSV)",
                data=stu_df[display_cols].to_csv(index=False).encode("utf-8"),
                file_name=f"{selected_roll}_{student_name.replace(' ', '_')}_Marks.csv",
                mime="text/csv"
            )

# ==========================================
# 4. MANAGE & EXPORT RECORDS
# ==========================================
elif menu == "🗂️ Manage Records":
    st.title("🗂️ Manage & Export Department Records")
    if df.empty:
        st.info("Database is currently empty.")
    else:
        st.dataframe(df, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            csv_export = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "📥 Export Complete Database (CSV)",
                data=csv_export,
                file_name="department_all_results.csv",
                mime="text/csv"
            )
        with col2:
            del_id = st.number_input("Enter Record ID to Delete", min_value=1, step=1)
            if st.button("Delete Record"):
                db.delete_record(del_id)
                st.warning(f"Deleted record ID {del_id}. Refresh page to view updated table.")