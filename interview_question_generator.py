import re
import os

# Define file paths
JOB_DESCRIPTION_PATH = "/home/matt/PycharmProjects/Gemini_cli_job_interviewer/job_description/job_description.txt"
INTERVIEW_QUESTIONS_PATH = "/home/matt/PycharmProjects/Gemini_cli_job_interviewer/interview_questions.md"

def read_job_description(file_path):
    """Reads the content of the job description file."""
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return None

def extract_technologies(job_description_content):
    """Extracts technologies from the job description."""
    # Look for lines starting with * followed by a capitalized word, or just capitalized words
    # that are likely technologies.
    technologies = []
    lines = job_description_content.split('\n')
    
    common_words = ["Job", "Title", "Location", "San Francisco", "CA", "Job Description", "We", "Senior", "Developer", "The", "Ideal", "Candidate", "Will", "Have", "Experience", "With", "Following", "Technologies", "And", "Or", "A", "To", "In", "For", "Our", "Join", "Team", "Looking", "But", "Also", "Its", "It"]

    for line in lines:
        # Match technologies in bullet points like '* Python'
        match_bullet = re.match(r'^\*\s*([A-Z][a-zA-Z0-9+\s#.]+)', line.strip())
        if match_bullet:
            technologies.append(match_bullet.group(1).strip())
        else:
            # Match capitalized words that are likely technologies, not common English words
            # This is a more aggressive filter and might need adjustment
            words = re.findall(r'\b([A-Z][a-zA-Z0-9+\s#.]+)\b', line)
            for word in words:
                if word not in common_words and len(word) > 1:
                    technologies.append(word.strip())

    # Ensure core technologies are always included if they are in the job description
    # This is a fallback in case the regex misses them
    if "Python" in job_description_content and "Python" not in technologies:
        technologies.append("Python")
    if "Django" in job_description_content and "Django" not in technologies:
        technologies.append("Django")
    if "Flask" in job_description_content and "Flask" not in technologies:
        technologies.append("Flask")
    if "PostgreSQL" in job_description_content and "PostgreSQL" not in technologies:
        technologies.append("PostgreSQL")
    if "Docker" in job_description_content and "Docker" not in technologies:
        technologies.append("Docker")
    if "Kubernetes" in job_description_content and "Kubernetes" not in technologies:
        technologies.append("Kubernetes")
    if "AWS" in job_description_content and "AWS" not in technologies:
        technologies.append("AWS")

    return sorted(list(set(technologies))) # Return unique and sorted

def main():
    job_description_content = read_job_description(JOB_DESCRIPTION_PATH)

    if not job_description_content:
        print(f"Error: Job description file not found at {JOB_DESCRIPTION_PATH}")
        return

    technologies = extract_technologies(job_description_content)
    print(f"Identified technologies: {technologies}")
    
    print("Please use the identified technologies to perform web searches and build your question bank.")

if __name__ == "__main__":
    main()
