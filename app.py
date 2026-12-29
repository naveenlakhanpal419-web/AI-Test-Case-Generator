
import streamlit as st
import re
from app.database.test_case_repository import (save_test_cases,get_test_cases)
from app.database.requirement_repository import (save_requirement,get_requirements)
from app.service.ai_service import generate_and_validate_test_cases
from app.service.json_service import export_test_cases
from app.service.excel_service import export_test_cases_to_excel
from app.service.document_service import (extract_text_from_pdf,extract_text_from_docx)
from app.service.evaluation_service import evaluate_test_case

st.title("AI Test Case Generator")
st.write("Generate test cases using AI.")

# TEST CASE HISTORY
st.subheader("Test Case History")

requirements = get_requirements()

if requirements:

    requirement_options = {
        f"{item['requirement_name']} (ID: {item['id']})": item["id"]
        for item in requirements
    }

    selected_requirement = st.selectbox(
        "Select Previous Requirement",
        options=list(requirement_options.keys())
    )

    selected_requirement_id = requirement_options[selected_requirement]

    previous_test_cases = get_test_cases(selected_requirement_id)

    if previous_test_cases:

        st.success(
            f"Found {len(previous_test_cases)} saved test cases."
        )

        # Display saved test cases
        st.dataframe(
            [dict(test_case) for test_case in previous_test_cases],
            use_container_width=True
        )

        # Prepare data for exporting history
        history_data = {
            "test_cases": [
                {
                    "test_case_id": item["test_case_id"],
                    "scenario": item["scenario"],
                    "test_type": item["test_type"],
                    "preconditions": item["preconditions"],
                    "test_steps": item["test_steps"],
                    "expected_result": item["expected_result"],
                    "priority": item["priority"]
                }
                for item in previous_test_cases
            ]
        }

        # Create unique filenames using requirement ID
        history_file_name = (
            f"requirement_{selected_requirement_id}_test_cases"
        )

        # Export history to JSON
        history_json_path = export_test_cases(
            history_data,
            f"exports/{history_file_name}.json"
        )

        # Export history to Excel
        history_excel_path = export_test_cases_to_excel(
            history_data,
            f"exports/{history_file_name}.xlsx"
        )

        # History download buttons
        col1, col2 = st.columns(2)

        with col1:

            with open(history_json_path, "rb") as file:

                st.download_button(
                    label="Download History JSON",
                    data=file,
                    file_name=f"{history_file_name}.json",
                    mime="application/json"
                )

        with col2:

            with open(history_excel_path, "rb") as file:

                st.download_button(
                    label="Download History Excel",
                    data=file,
                    file_name=f"{history_file_name}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

    else:

        st.info("No test cases found for this requirement.")

else:

    st.info("No previous requirements found.")


st.divider()

# GENERATE NEW TEST CASES

testing_type = st.selectbox(
    "Select Testing Type",
    ["API Testing", "Web Application Testing"]
)

if testing_type == "API Testing":
    st.subheader("Enter API Requirement")
else:
    st.subheader("Enter Web Application Requirement")


placeholder_text = (
    "Enter API requirements here..."
    if testing_type == "API Testing"
    else "Enter web application requirements here..."
)


requirement_name = st.text_input(
    "Requirement Name",
    placeholder="e.g. Login API"
)


# Upload requirement document

uploaded_file = st.file_uploader(
    "Upload Requirement Document (PDF or DOCX)",
    type=None
)


# Extract requirement text

if uploaded_file:

    file_extension = uploaded_file.name.lower().rsplit(".", 1)[-1]

    if file_extension == "pdf":
        requirement = extract_text_from_pdf(uploaded_file)

    elif file_extension == "docx":
        requirement = extract_text_from_docx(uploaded_file)

    else:
        requirement = ""
        st.error("Unsupported file format. Please upload a PDF or DOCX file.")

    if requirement and not requirement.strip():
        st.warning(
            "No readable text found in the document. "
            "Please upload a document containing readable text."
        )

    st.text_area(
        "Extracted Requirement Text",
        value=requirement,
        height=250,
        disabled=True
    )

else:

    requirement = st.text_area(
        "Requirement Description",
        placeholder=placeholder_text
    )

# GENERATE, SAVE AND EXPORT

if st.button("Generate Test Cases"):

    if requirement_name.strip() and requirement.strip():

        with st.spinner("Generating test cases..."):

            result = generate_and_validate_test_cases(requirement)

        if result:
            
        # Evaluate generated test cases using GEval

            evaluations = []

            with st.spinner("Evaluating generated test cases..."):

                for test_case in result.test_cases:

                    evaluation = evaluate_test_case(
                        requirement,
                        test_case
                    )

                    evaluations.append(evaluation)

            requirement_id = save_requirement(
                requirement_name=requirement_name.strip(),
                requirement_description=requirement.strip(),
                testing_type=testing_type
            )

            save_test_cases(
                requirement_id=requirement_id,
                test_cases=result.test_cases
            )

            st.success("Test cases generated and saved successfully!")

            st.subheader(f"Test Cases: {requirement_name}")

            data = result.model_dump()

            data["requirement_name"] = requirement_name.strip()
            data["testing_type"] = testing_type

            # Create safe filename

            file_name = re.sub(
                r"[^a-zA-Z0-9]+",
                "_",
                requirement_name.strip()
            ).strip("_").lower()

            # Export JSON

            json_file_path = export_test_cases(
                data,
                f"exports/{file_name}.json"
            )

            # Export Excel

            excel_file_path = export_test_cases_to_excel(
                data,
                f"exports/{file_name}.xlsx"
            )

            # Download buttons

            col1, col2 = st.columns(2)

            with col1:

                with open(json_file_path, "rb") as file:

                    st.download_button(
                        label="Download JSON",
                        data=file,
                        file_name=f"{file_name}.json",
                        mime="application/json"
                    )

            with col2:

                with open(excel_file_path, "rb") as file:

                    st.download_button(
                        label="Download Excel",
                        data=file,
                        file_name=f"{file_name}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

            # Display newly generated test cases

            # Display newly generated test cases

            st.dataframe(
                [test_case.model_dump() for test_case in result.test_cases],
                use_container_width=True
            )

            # Display GEval evaluation results

            st.subheader("AI Evaluation Results")

            evaluation_data = []

            for test_case, evaluation in zip(
                result.test_cases,
                evaluations
            ):
                evaluation_data.append({
                    "Test Case ID": test_case.test_case_id,
                    "Scenario": test_case.scenario,
                    "Score": evaluation["score"],
                    "Status": (
                        "Passed" if evaluation["passed"]
                        else "Needs Review"
                    ),
                    "Feedback": evaluation["reason"]
                })

            st.dataframe(
                evaluation_data,
                use_container_width=True
            )

        else:

            st.error("Failed to generate valid test cases.")

    else:

        st.warning(
            "Please enter both the requirement name and description."
        )
