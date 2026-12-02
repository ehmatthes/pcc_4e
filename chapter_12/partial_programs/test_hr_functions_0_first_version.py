from hr_functions_0_first_version import get_job_title

def test_job_role_level():
    """Do jobs with a role and level work?"""
    job_title = get_job_title("Software Engineer", "Junior")
    assert job_title == "Junior Software Engineer"
