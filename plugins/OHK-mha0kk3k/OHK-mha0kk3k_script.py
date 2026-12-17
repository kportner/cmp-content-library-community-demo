def get_options_list(field, **kwargs):
    """
    A working sample that returns a dynamically generated list of options.

    :param field: The field you are generating options for (of type CustomField or its subclass HookInput).

    See the "Generated Parameter Options" section of the docs for more info and the CloudBolt forge
    for more examples: https://github.com/CloudBoltSoftware/cloudbolt-forge/tree/master/actions/cloudbolt_plugins
    """

    # In the simple cases where the label shown to users is the same as the value to be saved,
    # return a simple list of values
    print(f"kwargs: {kwargs}")

    # Otherwise, define the database values and labels as a list of 2-tuples.
    options = [
        (1, 'One'),
        (2, 'Two'),
        (3, 'Three'),
    ]

    return {
        'options': options,
    }