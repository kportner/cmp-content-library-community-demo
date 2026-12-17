"""
This is a working sample CloudBolt plug-in for you to start with. The run method is required,
but you can change all the code within it. See the "CloudBolt Plug-ins" section of the docs for
more info and the CloudBolt forge for more examples:
https://github.com/CloudBoltSoftware/cloudbolt-forge/tree/master/actions/cloudbolt_plugins
"""
from common.methods import set_progress


def run(job, *args, **kwargs):
    control_param1 = "{{ control_param1 }}"
    control_param2 = "{{ control_param2 }}"
    dep_param1 = "{{ dep_param1 }}"
    
    set_progress(f"control_param1: {control_param1}")
    set_progress(f"control_param2: {control_param2}")
    set_progress(f"dep_param1: {dep_param1}")


    return {"status": "SUCCESS", "": ""}
    

def generate_options_for_control_param1(control_value=None, control_value_dict=None, **kwargs):
    options = [
        ("CV1_1", "Option 1"),
        ("CV1_2", "Option 2"),
        ("CV1_3", "Option 3"),
    ]

    return options   
    
def generate_options_for_control_param2(*args, **kwargs):
    options = [
        ("CV2_1", "Option 1"),
        ("CV2_2", "Option 2"),
        ("CV2_3", "Option 3"),
    ]
    
    return options
    
def generate_options_for_dep_param1(control_value=None, control_value_dict=None, **kwargs):
    options = [
            ("OPT1", "Option Default 1"),
            ("OPT2", "Option Default 2"),
            ("OPT3", "Option Default 3"),
        ]
    
    if not control_value and not control_value_dict:
        return options
        
    control_val1 = control_value_dict.get("control_param1")
    control_val2 = control_value_dict.get("control_param2")
    
    if control_val1 == "CV1_1" and control_val2 == "CV2_2":
        options = [
            ("OPT1", "Option 1"),
            ("OPT2", "Option 2"),
            ("OPT3", "Option 3"),
        ]
    else:
        options = [
            ("OPT4", "Option 4"),
            ("OPT5", "Option 5"),
            ("OPT6", "Option 6"),
        ]

    return options