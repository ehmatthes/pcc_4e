def get_job_title(role, level, location=""):
    """Return a person's full job title."""
    job_title = f"{level} {role}"
    if location:
        job_title += f", {location}"

    return job_title
