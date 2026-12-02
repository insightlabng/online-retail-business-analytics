from pathlib import Path
import yaml
from urllib.parse import urlparse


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
    if config['project']['methodology'] == '':
        raise ValueError("Project Methodology cannot be empty")

    # 2. validate integer 
    if not isinstance(config['project']['methodology'], str):
        raise ValueError("Project Methodology must be string.")

    # 3. validate whitespace
    if config['project']['methodology'].isspace():
        raise ValueError("Project methodology cannot be whitespaces.")

    # validate python version
    # test must be a string
    if not isinstance(config['project']['python_version'], str):
        raise ValueError("Python version must be string")

    # test must be a non-empty string
    if config['project']['python_version'] == '':
        raise ValueError("Python version cannot be empty.")
    
    # validate leading and trailing whitespace 
    if config['project']['python_version'].strip() != config['project']['python_version']:
        raise ValueError("Leading and or trailig whitespace not allowed in python version")

    # test must not contain whitespace
    if config['project']['python_version'].isspace():
        raise ValueError("Project python version cannot be whitespace.")   

# validate dataset name
    # validate dataset name non-string.
    if not isinstance(config['dataset']['name'], str):
        raise ValueError("Dataset name must be string.")
 
    # validate dataset name is empty
    if config['dataset']['name'] == '':
        raise ValueError("Dataset name cannot be empty.")


    # validate dataset name whitespace only.
    if config['dataset']['name'].isspace():
        raise ValueError("Leading and or trailing whitespace not allowed in dataset name.")

    # validate leading / trailing whitespace.
    if config['dataset']['name'].strip() != config['dataset']['name']:
        raise ValueError("Dataset name must not have leading or trailing whitespace.")

    # dataset source 
    # dataset source 
    if config['dataset']['source'] == '':
        raise ValueError("Dataset source cannot be empty.")

    # dataset source empty 
    if not isinstance(config['dataset']['source'], str):
        raise ValueError("Dataset source mu be ineger.")

    # datasett source whitespace
    if config['dataset']['source'].isspace():
        raise ValueError("Dataset source cannot be.")

    # dataset source valid url
    parsed_url = urlparse(config['dataset']['source'])

    if parsed_url.scheme not in ('http', 'https') or not parsed_url.netloc:
        raise ValueError("Datasett source must be a valid HTTP or HTTPS URL.")
    
    # dataset filename 
    # 1. filename must be a string.
    if not isinstance(config['dataset']['filename'], str):
        raise ValueError("Dataset filename must be a string.") 

    # 2. It must not be an empty string.
    if config['dataset']['filename'] == '':
        raise ValueError("Dataset filename must not be an empty string.")

    # 3. It must not consist entirely of whitespace.
    if config['dataset']['filename'].isspace():
        raise ValueError("Dataset filename must not consist entirely of whitespace.")

    # 4. It must not have leading or trailing whitespace.
    if config['dataset']['filename'].strip() != config['dataset']['filename']:
        raise ValueError("Dataset filename must not have leading or trailing space.")

    # Validae dataset format
    # 1. dataset format must be a string.
    if not isinstance(config['dataset']['format'], str):
        raise ValueError("Dataset format must be a string")

    # 2. Dataset format must not be empty 
    if config['dataset']['format'] == '':
        raise ValueError("Dataset format must not be empty.")

    # 3. Dataset format must not contain only whitespace.
    if config['dataset']['format'].isspace():
        raise ValueError("Dataset format must not be whitespace only.")

    # 4.Dataset format must not have leading or trailing whitespace.
    if config['dataset']['format'].strip() != config['dataset']['format']:
        raise ValueError("Dataset format must not contain trailing or leading whitespace.")
    
    # validate paths filed raw_data
    # 1. test paths raw_data must be string.
    if not isinstance(config['paths']['raw_data'], str):
        raise ValueError("Paths raw_data must be a string.")
    
    # 2. test paths raw_data is non empty string. 
    if config['paths']['raw_data'] == '':
        raise ValueError("Paths field, raw_data cannot not be empty.")
    
    # 3. test paths raw_data for complete whitespace.
    if config['paths']['raw_data'].isspace():
        raise ValueError("Paths field, raw_data cannot be whitespace.")
    
    # 4. tests path raw_data for leading or trailing spaces.
    if config['paths']['raw_data'].strip() != config['paths']['raw_data']:
        raise ValueError("Paths field raw_data cannot have leading or trailing errors.")

    # Test Paths Interim_data
    # 1. paths interim_datta non string
    if not isinstance(config['paths']['interim_data'], str):
        raise ValueError("Path interim_data must be string.")
     
    # 2. paths interim_data emtpy string
    if config['paths']['interim_data'] == '':
        raise ValueError("Paths interim_data cannot be empty string.")

    # 3. patths interim_data whitespace only.
    if config['paths']['interim_data'].isspace():
        raise ValueError("Paths interim_data cannot be whitespace.")

    # 4 paths interim_data leading or trailing whitespace.
    if config['paths']['interim_data'].strip() != config['paths']['interim_data']:
        raise ValueError("Paths interim_data cannot have leading or trailing whitespace.")
    
    # Test paths processed_data
    # 1. Test Paths processed_data non string
    if not isinstance(config['paths']['processed_data'], str):
        raise ValueError("Paths processed_data must be string.")
    
    # 2. Test paths processed_data empty string
    if config['paths']['processed_data'] ==  '':
        raise ValueError("Paths processed_data cannot be empty.")

    # 3. Test paths processed_data whitespace_only
    if config['paths']['processed_data'].isspace():
        raise ValueError("Paths processed data cannot be whitespace only.")

    # 4. Test paths processed_data leading or trailing whitespace.
    if config['paths']['processed_data'].strip() != config['paths']['processed_data']:
        raise ValueError("Paths processed data cannot have leading or trailing whitespace.")
    
    # Test paths documentation
    # 1. paths documentation non string.
    if not isinstance(config['paths']['documentation'], str):
        raise ValueError("Paths documentation must be string.")

    # 2. paths documentation empty string
    if config['paths']['documentation'] == '':
        raise ValueError("Paths documentation cannot be empty string.")

    # 3. paths documentation whitespace_only
    if config['paths']['documentation'].isspace():
        raise ValueError("Paths documentation cannot be whitespace only.")

    # 4 paths documentation leading or trailing whitespace.
    if config['paths']['documentation'].strip() != config['paths']['documentation']:
        raise ValueError("Paths documentation cannot have leading or trailing whitespace.")
    
    # Validate  executtion overwrite_outputs
    # 1.The value must be a Boolean. True or False
    if type(config['execution']['overwrite_outputs']) is not bool:
        raise ValueError(
            "Execution overwriter_outputs must be a Boolean (False or True)."
        )
   
   
    # 2. execution overwrite_outputs 'False'

    # 3. execution overwrite_outputs is 1

    # 4. executtion overwrite_outputs is 0
    
    # 5. execution overwrite_outputs is None.
    
    return config

def load_project_config(config_path = None):
    """
    Loads and validates configuration, then return the validated configuration.

    Parameters
    ---------
    config_path: str or pathlib.Path, optional 
        Path to an alternative YAML configuration file.
        If ommitted, the default configg/config.yaml is used.
        Default: None 

    Returns
    -------
    dict:
        A validated project configuration dictionary.

    Raises
    ------
    FileNotFoundError
        If the configuration file does not exist.

    IsADirectoryError
        If the supplied path points to a directory.

    TypeError
        If config_path is neither a string nor a Path object.

    ValueError
        If the configuration contains invalid values.

    yaml.YAMLError
        If the YAML file contains invalid syntax.
    """
    # Determine the default configuration location.
    # __file__ refers to this configuration.py file.
    # Its parent is src/, and the next parentis the project root.
    project_root = Path(__file__).resolve().parent.parent

    # use the default configuration file when no alternative is supplied.
    if config_path is None:
        config_path = project_root / "config" / "config.yaml"

    # Load the YAML configuration
    config = load_config(config_path)
    validated_config = validate_config(config)
    
    return validated_config

