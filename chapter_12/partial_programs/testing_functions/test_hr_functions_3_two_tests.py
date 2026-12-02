from hr_functions_2_location_optional import get_job_title

def test_job_role_level():
    """Do jobs with a role and level work?"""
    job_title = get_job_title("Software Engineer", "Junior")
    assert job_title == "Junior Software Engineer"

def test_job_location():
    """Do jobs with a location work?"""
    job_title = get_job_title(
        "Software Architect", "Senior", "remote")
    assert job_title == "Senior Software Architect, remote"
