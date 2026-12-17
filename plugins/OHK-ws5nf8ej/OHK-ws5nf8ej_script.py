from utilities.logger import ThreadLogger
logger = ThreadLogger(__name__)

def get_options_list(field, control_value=None, control_value_dict=None, **kwargs):
    """
    Working sample of how to regenerate options for 'field' based on the value of the controlling field(s)
    field: This is the dependent field (of type CustomField or its subclass HookInput)
    control_value: If there is only one controlling field, this will be the value entered on the form for that field.
    control_value_dict: Contains all names and values of all controlling fields on the form.

    See the "Generated Parameter Options" section of the docs for more info and the CloudBolt forge
    for more examples: https://github.com/CloudBoltSoftware/cloudbolt-forge/tree/master/actions/cloudbolt_plugins
    """
    logger.info(f"LWA: bp2 kwargs: {kwargs}")
    options = []
    if not control_value and not control_value_dict:
        # This method is called when calculating predicted costs, and in some cases there will be no control values,
        # so it is important to always include a check for this situation.
        return options

    if control_value_dict and len(control_value_dict) > 1:
        # This will be the case when there are multiple controlling fields. Each will have a key in this dictionary.
        options = [f"Option #{i} for control values {str(control_value_dict)}" for i in range(5)]
    elif control_value:
        # This will be the case when there is just one controlling field.
        options = [f"Option #{i} for control values {control_value}" for i in range(5)]

    if not options:
        # The code flow should not actually get here, but this shows how `options` can also be a list of 2-tuples with
        # different database values and display labels for each option.
        options = [(1, 'Generic option #1'),
                   (2, 'Generic option #2')]

    return dict(
        options=options,
        override=True,
        sort=True,
    )