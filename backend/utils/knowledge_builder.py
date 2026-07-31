def build_ground_truth(
    reference_knowledge,
    teaching_modules
):

    return f"""
REFERENCE KNOWLEDGE

{reference_knowledge}


TEACHING MODULES

{teaching_modules}
"""