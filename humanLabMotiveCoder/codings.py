winter_codings = [
    'aff',
    'ach',
    'pow',
    'null'
]

human_lab_codings = [
    'CA',  #  trust -> aff
    'SA',  # trust -> aff
    'AT',  # trust -> aff
    'CYN',  # mistrust -> null
    'NRA',  # mistrust -> null
    'DLG',  # dialog -> null
    'sexgoal',  # null
    'ach',
    'pow',
    'null'
]


def human_lab_to_winter_code(human_lab_code: str) -> str:
    """
    Converts a human-labeled code into its corresponding winter code.

    :param human_lab_code: The human-labeled code to be converted.
    :type human_lab_code: str
    :return: The corresponding winter code.
    :rtype: str
    :raises ValueError: If the provided `human_lab_code` is not recognized in the predefined set.
    """
    if human_lab_code in ['CA', 'SA', 'AT']:
        return 'aff'
    elif human_lab_code in ['CYN', 'NRA', 'DLG']:
        return 'null'
    elif human_lab_code == 'sexgoal':
        return 'null'
    elif human_lab_code in ['ach', 'pow', 'null']:
        return human_lab_code
    else:
        raise ValueError(f"Unknown code: {human_lab_code}")
