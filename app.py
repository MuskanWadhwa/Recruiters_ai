from utils import read_docx
from config import JOB_DESCRIPTION
from gemini_parser import extract_job_information


def main():

    print("=" * 60)
    print("READING JOB DESCRIPTION")
    print("=" * 60)

    job_text = read_docx(JOB_DESCRIPTION)

    print(job_text)

    print("\n")

    print("=" * 60)
    print("EXTRACTING REQUIREMENTS USING GEMINI")
    print("=" * 60)

    requirements = extract_job_information(job_text)

    print(requirements)


if __name__ == "__main__":
    main()