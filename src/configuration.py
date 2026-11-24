from pathlib import Path
import yaml


def load_config(config_path):
    """
    Load project configuration settings from a YAML file

    Parameters
    ----------
    config_path : str or  pathlib.Path
        Path to the YAML configuration file.

    Returns
    -------
    dict
        A dictionary containing the parsed configuration settings.

    Raises
    ------
    FileNotFoundError
        If the specified configuration file does not exist.

    yaml.YAMLError
            If the YAML file contains invalid syntax or cannot be parsed.

    ValueError
        If the YAML file is empty or its root structure is not a mapping.

    TypeError
        If config_path is neither a string nor a Path objects.
    
    IsADirectoryError
        If config_path is a directory not a file.
    Notes
    -----
    - Use yaml.safe_load() to parse the YAML file. 
    - Convert the supplied path to a pathlib.Path object.
    - Verify that the resulting configuration is a dictionary.
    - Do not modify the configuration file.
    - Do not silently substitute default settings when configuration loading fails.
    """
    
    # confirm file path is either str or Path object    
    if not isinstance(config_path, (str, Path)):
        raise TypeError(f"{config_path} is neither a string nor a Path object")
    
    # create Path object from str (or Path) path
    config_path = Path(config_path)
    # Confirm file exists
    if not config_path.exists(): # config_path.is_file():
        raise FileNotFoundError(f"{config_path} does not exist")
    
    if not config_path.is_file():
        raise IsADirectoryError(f"{config_path} is a directory, not a file")

    with open(config_path, "r", encoding='utf-8') as config_file:
        data = yaml.safe_load(config_file)
    
    # confirm configuration file is not empty
    if data is None:
        raise ValueError(f"Empty configuration file: {config_path}")
    
    # confirm the returned data is nothing but dictionary
    if not isinstance(data, dict):
        raise ValueError(f"Configuration root is not a dictionary : {config_path}")
        
    return data


def validate_config(config):
    """
    Validate the structure and required values of the project 
    configuration dictionary.

    Parameters
    ----------
    config : dict 
        Configuration dictionary loaded from the YAML file.

    Returns
    -------
    dict
        The validated configuration dictionary.

    Raises
    ------
    TypeError
        If config is not a dictionary.

    ValueError
        If required sections or field are missing, or if 
        configuration values are invalid.
    """
    # validate loaded config is dictionary
    if not isinstance(config, dict):
        raise TypeError(f"{config} must be of type dict (dictionary).")
    
    # validates loaded configuration is not emptty
    if not config:
        raise ValueError(f"{config} must be non-empty dict (dictionary)")

    # Validate required sections are present
    required_sections = ['project', 'dataset', 'paths', 'execution']
    missing_section = []
    for section in required_sections:
        if section not in config:
            missing_section.append(section) # increase missing section
    
    if missing_section:
        raise ValueError(f"{missing_section} is missing in the configuration")

    # validate required section value typle 
    invalid_config = []
    for item in required_sections:
        if not isinstance(config[item], dict):
            invalid_config.append(item)
    if invalid_config:
        raise ValueError(f"The following configuration sections : {invalid_config} must contain dictionary values")
    
    # Validate required fields
    # 1. Project required fields
    required_fields = ['name', 'version', 'methodology', 'python_version']
    missing_fields = []
    for item in required_fields:
        if item not in config['project']:
            missing_fields.append(item)
    # raise exception only when a field is missing 
    if missing_fields:
        raise ValueError(f"The field(s) : {missing_fields} is/are missing.")

    # validate required dataset fields
    # 2. Dataset required field 
    required_fields = ['name', 'source', 'filename','format']
    missing_fields = [] # collect missing fields 
    for item in required_fields:
        if item not in config['dataset']:
            missing_fields.append(item)
    # raise value error exception only when at least a field is missing
    if missing_fields:
        raise ValueError(f"The field(s) : {missing_fields} is/are missing.")

    # validate required paths fields 
    # 3. Paths required field 
    required_fields = ['raw_data', 'interim_data', 'processed_data', 'documentation']
    missing_fields = []
    for item in required_fields:
        if item not in config['paths']:
            missing_fields.append(item)
    # raise value error exception only when at least a field is missing
    if missing_fields:
        raise ValueError(f"The field(s) : {missing_fields} is/are missing.")

    # Validate required executtion fields
    # 4. overwriter_outputs required field
    required_fields = ['overwrite_outputs']
    missing_fields = []
    for item in required_fields:
        if item not in config['execution']:
            missing_fields.append(item)
    # raise ValueError exception on when at least a field is missing 
    if missing_fields:
        raise ValueError(f"The fields(s) : {missing_fields} is/are missing.")

    # Validate project name is not empty 
    if config['project']['name'] == '':
        raise ValueError(f"The field(s) {config['project']['name']} cannot be empty.")

    # Validate project name cannot be a number / integer
    if type(config['project']['name']) is not str:
        raise ValueError(f"Project name must be a string.")
    
    # validate project name cannot be whitespace 
    if config['project']['name'].isspace():
        raise ValueError("Project name must contain some letters.")

    # validate project name does not hahve leading or trailing whitespace.
    if config['project']['name'].strip() != config['project']['name']:
        raise ValueError(f"Project name cannot have leadingg or trailing while.")
   
    # Project Version Validation
    # 1. Validate the version is a string
    if type(config['project']['version']) != str:
        raise ValueError("Project version number must be string")

    # 2. empty string ==> validate project version is not empty string
    if config['project']['version'] == '':
       raise ValueError("Project version must contain alphanumeric values")
    
    # 3. Reject a whitespace-only string 
    if config['project']['version'].isspace():
        raise ValueError("Project version cannot be whitespac.")

    # validate project version is not whitespace
    # Reject leading or trailing whitespace.
    if config['project']['version'].strip() != config['project']['version']:
        raise ValueError("Leading or trailing space not allowed in version number.")

    # Validate Project Methology
    # 1. validate empty string 
    # Your code here 

    # 2. validate integer 
    # Your code here 

    # 3. validate whitespace
    # Your code here 
