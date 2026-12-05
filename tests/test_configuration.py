from _pytest import config

from src.configuration import load_config, validate_config
import pytest 
import yaml
from pathlib import Path 

config_path = 'config/config.yaml'

def test_load_config_valid_file():
    """ 
    Test that load_config successfully loads a valid YAML configuration file.
    
    Expected:
        - Returns a dictionary
        - Contains the expected project name.
        - Contains the expected dataset filename.
    """
    data = load_config("config/config.yaml")
    assert isinstance(data, dict)
    assert data['project']['name'] == "online_retail_business_performance_and_customer_analytics"
    assert data['dataset']['name'] == "UCI Online Retail"
    assert data['dataset']['filename'] == "Online_Retail.xlsx"

def test_load_config_missing_file(tmp_path):
    """
    Test that load_config raises FileNotFoundError when file is missing 

    Expected:
        - Raises FileNotFoundError exception when the config file is missing 
    """
    file_path = tmp_path / 'non_existent_file.yaml'
    with pytest.raises(FileNotFoundError):
        load_config(file_path)

def test_load_config_empty_file(tmp_path):
    """
    Tests that load_config raises ValueError when the config file is empty 
    returning None

    Expected:
        - Raises ValueError exception when the config file is empty
    """
    empty_file = tmp_path / 'empty_config.yaml'
    empty_file.write_text("", encoding='utf-8')

    with pytest.raises(ValueError):
        load_config(empty_file)

def test_load_config_invalid_root(tmp_path):
    """
    Tests that load_config raises ValueError when the data returned contains
    anything that is not dictionary.

    Expected:
        - Raises ValueError exception when the config file contains invalid data,
        non-dictionoary
    """
    file_path = tmp_path / 'invalid_config.yaml'
    file_path.write_text("- Sales \n- Customers\n- Products", encoding = 'utf-8')

    with pytest.raises(ValueError):
        load_config(file_path)

def test_load_config_invalid_syntax(tmp_path):
    """
    Test that load_config raises yaml.YAMLError
    when the YAML configuration contains invalid syntax
    """
    invalid_file = tmp_path / 'invalid_syntax.yaml'
    invalid_file.write_text("project:\n name: [online_retail", encoding="utf-8")

    with pytest.raises(yaml.YAMLError):
        load_config(invalid_file)


def test_load_config_invalid_argument():
    """
    Tests if the function will raise exception when invalid argument is passed

    Expected:
    --------
        - Raises TypeError when invalid arguments like  123 are passed for file path 
    """
    invalid_argument = 123
    with pytest.raises(TypeError):
        load_config(invalid_argument)


def test_load_config_valid_path_object():
    """
    Test that load_config successfully loads a YAML file
    when the file path is supplied as a pathlib.Path object

    Expected
    --------
        - Returns a dictionary containing the expected configuration. 
    """
    file_path = Path(config_path)
    data  =  load_config(file_path)
    assert isinstance(data, dict)
    assert data['project']['name'] == "online_retail_business_performance_and_customer_analytics"
    assert data['dataset']['name'] == "UCI Online Retail"
    assert data['dataset']['filename'] == "Online_Retail.xlsx"


def test_load_config_directory_path(tmp_path):
    """
    Test that load config raises IsADirectory when the supplied path 
    points to a directory
    
    Expected
    --------
        - Raises IsADirectory exception when the path is a directory not a file.
    """ 
    config_folder = tmp_path / 'config_folder/'
    config_folder.mkdir()
    with pytest.raises(IsADirectoryError):
        load_config(config_folder)

def test_validate_config_invalid_type():
    """
    Test that loaded config raises TypeError when the config is not dictionary.

    Expected
    --------
        - Raises TypeError exception when the supplied configuration is not a dictionary.
    """
    loaded_config = 123 
    with pytest.raises(TypeError):
        validate_config(loaded_config)

def test_validate_config_empty_dictionary():
    """
    Test that loaded config raises ValueError when the config is an empty dictionary.

    Expected
    --------
        - Raises ValueError exception when the supplied configuration is an empty dictionary.
    """
    loaded_config = {}
    with pytest.raises(ValueError):
        validate_config(loaded_config)

def test_validate_config_missing_section():
    """
    Test that validate_config raises ValueError
    when a required configuration section is missing.
    """
    sample_config = {
        'project':{},
        'dataset':{},
        'paths':{}
    }
    with pytest.raises(ValueError):
        validate_config(sample_config)

def test_validate_config_invalid_section_type():
    """
    Test that validate_config raises ValueError
    when a required configuration section is invalid, like being a string
    instead of a dictionary.

    Expected
    --------
        - Raises ValueError when a required and or supplied section is a string 
        instead of a dictionary.
    """
    misconfigured_required_section = {
        'project':'online_retail_business_performance_and_customer_analytics',
        'dataset':{},
        'paths':{},
        'execution':{}
    }
    with pytest.raises(ValueError):
        validate_config(misconfigured_required_section)

def test_validate_config_missing_project_field():
    """
    Test that validate_config raises ValueError
    when a required project field is not found.

    Expected
    --------
        - Raises ValueError when a required project field is not found.
    """
    data = load_config(config_path = config_path)
    data['project'].pop('name')
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_missing_dataset_field():
    """
    Test that validate_config raises ValueError
    when a required dataset field is not found 
    
    Expected
    --------
        - Raises ValueError when a required dataset field is missing
    """
    data = load_config(config_path = config_path)
    data['dataset'].pop('format')
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_missing_path_field():
    """
    Test that validate_config raises ValueError
    when a required path field is not found.

    Expected
    --------
        - Raises ValueError when a required paths field is missing.
    """
    data = load_config(config_path = config_path)
    data['paths'].pop('documentation')
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_missing_execution_field():
    """
    Test that validate_config raises ValueError
    when the required field overwrite_outputs is not found.
    
    Expected
    --------
        - Raises ValueError when the required overwrite_outputs is missing.
    """
    data = load_config(config_path = config_path)
    data['execution'].pop('overwrite_outputs')
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_accepts_valid_config():
    """
    Test that validate, raises exception only when config is invalid.

    Expected
    --------
        - Raises ValueError when the config is not valid 
    """
    data   = load_config(config_path = config_path)
    validated_data = validate_config(data)
    assert isinstance(validated_data, dict)  #  and data is config:
    assert validated_data is data

def test_validate_config_empty_project_name():
    """
    Test that validate raises raises ValueError
    when project name is empty string. 

    Expected
    --------
        - Raises ValueError when the config project name is empty string.
    """
    data = load_config(config_path = config_path)
    data['project']['name'] = '' # make project name empty 
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_non_string_project_name():
    """
    Test that validate raises ValueError when project name is not valid name now.

    Expected
    --------
        - Raises ValueError when the project name is invalid and non string.
    """
    data = load_config(config_path = config_path)
    data['project']['name'] = 123
    with pytest.raises(ValueError):
        validate_config(data)


def test_validate_config_whitespace_project_name():
    """
    Test that validate raises ValueError when project name is blank or entirely whitespace.

    Expected
    --------
        - Raises ValueError when project name is whitespace.
    """
    data = load_config(config_path = config_path)
    data['project']['name'] = '   '
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_project_name_with_trailing_whitespace():
    """
    Test that validation raises ValueError when project name with trailing whitespace.

    Expected
    --------
        - Raises ValueError when prjoect name ends with  whitespace 
    """
    data = load_config(config_path = config_path)
    data['project']['name'] = "some_name   "
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_project_name_with_leading_whitespace():
    """
    Test that validate raises ValueError when project name with leading whitespace.

    Expected
    --------
        - Raises ValueError when project name start with whitespaces.
    """
    data = load_config(config_path = config_path)
    data['project']['name'] = "   some_name"
    with pytest.raises(ValueError):
        validate_config(data)


def test_validate_config_whitespace_project_version():
    """
    Test that validate raises ValueError when project version is empty.

    Expected
    --------
        - Raises ValueError when project version is empty string.
    """
    data = load_config(config_path = config_path)
    data['project']['version'] = '   '
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_non_string_project_version():
    """
    Test that validate raises ValueError when project version is non-string.

    Expected
    --------
        - Raises ValueError when project version is non-string.
    """
    data = load_config(config_path = config_path) 
    data['project']['version'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_accepts_different_project_version():
    data = load_config(config_path = config_path)
    data['project']['version'] = "2.0.0"
    validate_config(data)

def test_validate_config_empty_project_methodology():
    """
    Test that project methodology is not empty.

    Expected
    --------
        - Raises ValueError when project methodology is empty
    """
    data = load_config(config_path = config_path)
    data['project']['methodology'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_non_string_project_methodology():
    """
    Test that project methodology is integer.
    
    Expected
    --------
        - Raises ValueError when project methodology is non-string - integer
    """
    data = load_config(config_path = config_path)
    data['project']['methodology'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_whitespace_project_methodology():
    """
    Test that project methodology is whitespace.

    Expected
    --------
        - Raises ValueError when project methodology is whitespaces.
    """
    data = load_config(config_path = config_path)
    data['project']['methodology'] = "   "
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_float_project_methodology():
    # set methodology to fload and expect ValueError
    """
    Test that project methodology is float.

    Expected
    --------
        - Raises ValueError when project methodology is float
    """
    data = load_config(config_path = config_path)
    data['project']['methodology'] = 12.5
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_none_project_methodology():
    # set methodology to None and expect ValueError
    """
    Test the project methodology is `None`

    Expected
    --------
        - Raises ValueError when the project methodology is None.
    """
    data = load_config(config_path = config_path)
    data['project']['methodology'] = None
    with pytest.raises(ValueError):
        validate_config(data)

# test python version
def test_validate_config_empty_python_version():
    """
    Test empty python version.

    Expected
    --------
        - Raises ValueError when empty python version.
    """
    data = load_config(config_path = config_path)
    data['project']['python_version'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_non_string_python_version():
    """ 
    Test for non string python version

    Expected
    --------
        - Raises ValueError when non string python version.
    """
    data = load_config(config_path=config_path)
    data['project']['python_version'] = 3.11
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_whitespace_python_version():
    """ 
    Test that python version is whitespace.

    Expected
    --------
        - Raises ValueError when python version is whitespace-only.
    """
    data = load_config(config_path = config_path)
    data['project']['python_version'] = '   '
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_python_version_leading_and_trailing_whitespace():
    """ 
    Test python version with leading or trailing whitespace.

    Expected
    --------
        - Raises ValueError when python version has leading and or trailing whitespace.
    """
    data = load_config(config_path = config_path)
    data['project']['python_version'] = "   some_values   "
    with pytest.raises(ValueError):
        validate_config(data)

# dataset name 
def test_validate_config_dataset_name_with_leading_whitespace():
    """ 
    Test dataset name with leading whitespace.

    Expected
    --------
        - Raises ValueError when dataset name has leading whitespace.
    """
    data = load_config(config_path = config_path)
    data['dataset']['name'] = "   some_name   "
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_name_empty():
    """ 
    Test dataset name is empty.

    Expected
    --------
        - Raises ValueError when empty daaset name.
    """
    data = load_config(config_path = config_path)
    data['dataset']['name'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_valiadte_config_dataset_name_non_string():
    """ 
    Test dataset name is non string.

    Expected
    --------
        - Raises ValueError("Dataset name must be string.")
    """
    data = load_config(config_path = config_path)
    data['dataset']['name'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_name_whitespace_only():
    """ 
    Test dataset name is whitespace only. 

    Expected
    --------
        - Raises ValueError when dataset name is whitespace only.
    """
    data = load_config(config_path = config_path)
    data['dataset']['name'] = "   "
    with pytest.raises(ValueError):
        validate_config(data)

# validate dataset source
def test_validate_config_dataset_source_not_empty():
    """ 
    Test dataset source empty.

    Expected
    --------
        - Raises ValueError when dataset source is empty.
    """
    data = load_config(config_path = config_path)
    data['dataset']['source'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_source_non_string():
    """ 
    Test dataset name non-string.

    Expected
    --------
        - Raises ValueError when dataset source is not string.
    """
    data = load_config(config_path = config_path)
    data['dataset']['source'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_source_whitespace():
    """ 
    Test dataset source whitespace.

    Expected
    --------
        - Raises ValueError when dataset source is whitespace.
    """
    data = load_config(config_path = config_path)
    data['dataset']['source'] = "   "
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_source_invalid_url():
    """ 
    Test dataset source valid url.

    Expected
    --------
        - Raises ValueError when dataset source url invalid.
    """
    data = load_config(config_path = config_path)
    data['dataset']['source'] = "not-a-valid-url"
    with pytest.raises(ValueError):
        validate_config(data)

# dataset filename validation
def test_validate_config_dataset_filename_string():
    """ 
    Test dataset filename is string.

    Expected
    --------
        - Raises ValueError when dataset filename is not string.
    """
    data = load_config(config_path = config_path)
    data['dataset']['filename'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_filename_empty():
    """ 
    Test dataset filename empty.
    
    Expected
    --------
        - Raises ValueError when dataset filename is empty.
    """
    data = load_config(config_path = config_path)
    data['dataset']['filename'] = ''
    with pytest.raises(ValueError):
        validate_config(data)
    

def test_validate_config_dataset_filename_whitespace():
    """ 
    Test dataset filename whitespace.
    Expected
    --------
        - Raises ValueError when dataset filename is whitespace.
    """
    data = load_config(config_path = config_path)
    data['dataset']['filename'] = '   '
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_filename_leading_trailing_whitespace():
    """ 
    Test dataset filename leading and trailing whitespace.
    Expected
    --------
        - Raises ValueError when leading or trailing whitespace.
    """
    data = load_config(config_path = config_path)
    data['dataset']['filename'] = ' Online_Retail.xlsx '
    with pytest.raises(ValueError):
        validate_config(data)

# test dataset format 
def test_validate_config_dataset_format_non_string():
    """ 
    Test dataset format non string.

    Expected
    --------
        - Raises ValueError when dataset format is non string.
    """
    data = load_config(config_path = config_path)
    data['dataset']['format'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_format_empty_string():
    """ 
    """
    data = load_config(config_path = config_path)
    data['dataset']['format'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_format_whitespace_only():
    """ 
    Test dataset format being whitespace only.

    Expected
    --------
        - Raises ValueError when dataset format is whitespace only.
    """
    data = load_config(config_path = config_path)
    data['dataset']['format'] = '   '
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_dataset_format_leading_trailing_whitespace():
    """ 
    Test dataset format leading and trailing whitespace.

    Expected
    --------
        - Raises ValueError when dataset format has leading or trailing whitespace.
    """
    data = load_config(config_path = config_path)
    data['dataset']['format'] = ' xlsx '
    with pytest.raises(ValueError):
        validate_config(data)

# validate paths fields.
def test_validate_config_paths_raw_data_non_string():
    """ 
    Test dataset paths raw_data non string.

    Expected
    --------
        - Raises ValueError exception when the raw_data path is not a string.
    """ 
    data = load_config(config_path = config_path)
    data['paths']['raw_data'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_raw_data_empty_string():
    """ 
    Test that raw data paths is not empty string.

    Expected
    --------
        - Raises ValueError exception  when raw data paths is empty string.
    """
    data = load_config(config_path = config_path)
    data['paths']['raw_data'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_raw_data_whitespace_only():
    """ 
    Test thatt the raw data paths is not whitespace.

    Expected
    --------
        - Raises ValueError exception when raw data paths is whitespace only.
    """
    data = load_config(config_path = config_path)
    data['paths']['raw_data'] = "   "
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_raw_data_leading_trailing_whitespace():
    """ 
    Test  raw data paths does has leading or trailing whitespaces.

    Expected
    --------
        - Raises ValueError when the raw data paths has leading or trailing whitespace.
    """
    data = load_config(config_path = config_path)
    data['paths']['raw_data'] = " raw_data "
    with pytest.raises(ValueError):
        validate_config(data)


# test interim_data
def test_validate_config_interim_data_non_string():
    """ 
    Tests interim data non string.

    Expected
    --------
        - Raises ValueError exception when the interim data is not string.
    """
    data = load_config(config_path = config_path)
    data['paths']['interim_data'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_interim_data_empty_string():
    """ 
    Tests that paths interima_data is not empty string.

    Expected
    --------
        - Raises ValueError when paths field interim_data is empty string.
    """
    data = load_config(config_path = config_path)
    data['paths']['interim_data'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_interim_data_whitespace_only():
    """ 
    Tests that paths interim_data is whitespace only.

    Expected
    --------
        - Raises ValueError exception when paths interim_data is whitespace only.
    """
    data = load_config(config_path = config_path)
    data['paths']['interim_data'] = "   "
    with pytest.raises(ValueError):
        validate_config(data)


def test_validate_config_paths_interim_data_leading_trailing_whitespace():
    """ 
    Tests that paths interim_data leading or trailing whitespace.

    Expected
    --------
        - Raises ValueError exception when paths interim_data has leading or trailing whitespace.
    """
    data = load_config(config_path = config_path)
    data['paths']['interim_data'] = "  interim_data "
    with pytest.raises(ValueError):
        validate_config(data)


# test processed_data
def test_validate_config_paths_processed_data_non_string():
    """
    Test processed_data is not string.

    Expected
    --------
        - Raises ValueError exception when processed_data is not a string.
    """
    data = load_config(config_path = config_path)
    data['paths']['processed_data'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_processed_data_empty_string():
    """  
    Tests paths processed data is empty string.

    Expected
    --------
        - Raises ValueError exception when processed_data is empty string.
    """
    data = load_config(config_path = config_path)
    data['paths']['processed_data'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_processed_data_whitespace_only():
    """ 
    Tests paths processed_data is whitespace only.

    Expected
    --------
        - Raises ValueError exception when processed_data is whitespaces.
    """
    data = load_config(config_path = config_path)
    data['paths']['processed_data'] = "   "
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_processed_data_leading_trailing_whitespace():
    """  
    Tests paths interim_data has  leading or trailing whitespace.
    
    Expected
    --------
        - Raises ValueError exception when paths interim_data has leading or trailing whitespace
    """
    data = load_config(config_path = config_path)
    data['paths']['processed_data'] = ' processed_data '
    with pytest.raises(ValueError):
        validate_config(data)

# test documentation
def test_validate_config_paths_documentation_non_string():
    """  
    Tests paths documentation is not string.

    Expected
    --------
        - Raises ValueError exception when paths documentation is non string.
    """
    data = load_config(config_path = config_path)
    data['paths']['documentation'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_documentation_empty_string():
    """ 
    Tests paths documentation is empty string.

    Expected
    --------
        - Raises ValueError exception when paths documentation is empty string.
    """
    data = load_config(config_path = config_path)
    data['paths']['documentation'] = ''
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_documentation_whitespace_only():
    """ 
    Tests paths documentation is whitespace only.

    Expected
    --------
        - Raises ValueError exception when paths documentation is whitespace only.
    """
    data = load_config(config_path = config_path)
    data['paths']['documentation'] = '   '
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_paths_documentation_leading_trailing_whitespace():
    """ 
    Tests documentation has leading or trailing whitespace.

    Expected
    --------
        - Raise ValueError exception when paths documentation has leading or trailing whitespace.
    """
    data = load_config(config_path = config_path)
    data['paths']['documentation'] = ' docs '
    with pytest.raises(ValueError):
        validate_config(data)

    # Validate execution.overwrite_outputs
    # 1. Accept True
def test_validate_config_execution_overwrite_output_true():
    """ 
    Test execution overwrite_outputs is true.

    Expected
    --------
        - Raises ValueError exception when execution overwrite_outputs is "True"
    """
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = True
    returned_data = validate_config(data)
    assert data is returned_data

    # 2. . Accept False
def test_validate_config_execution_overwrite_output_false():
    """ 
    Test  execution overwrite_outputs is false.

    Expected
    --------
        - Raises ValueError exception when execution overwrite_output is "False"
    """
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = False
    returned_data = validate_config(data)
    assert data is returned_data
    


    # 3. Reject strings such as 1 # "True" and "True".
def test_validate_config_execution_overwrite_output_integer_1():
    """ 
    Test execution overwrite_output is integer number.

    Expected
    --------
        - Raises ValueError exception when execution overwrite_outputs is integer.
    """
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = 1
    with pytest.raises(ValueError):
        validate_config(data)

    # 4. Reject integers such as 0
def test_validate_config_execution_overwrite_output_0():
    """ 
    Test execution overwrite_outputs is 0

    Expected
    --------
        - Raises ValueError exception when overwrite_outputs is 0
    """
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = 0
    with pytest.raises(ValueError):
        validate_config(data)

    # 5. Reject None
def test_validate_config_execution_overwrite_outputs_none():
    """ 
    Tests execution overwrite_outputs is None.

    Expected
    --------
        - Raises ValueError exception when overwrite_outputs is None.
    """
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = None
    with pytest.raises(ValueError):
        validate_config(data) 


def test_validate_config_execution_overwrite_outputs_string_true():
    """ 
    Test execution Overwriteoutputs.

    Expected
    --------
        -Raises ValueError exception when overwrite_outputs = 'false'
    """
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = 'true'
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_execution_overwrite_outputs_string_false():
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = 'false'
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_execution_overwrites_float():
    data = load_config(config_path = config_path)
    data['execution']['overwrite_outputs'] = 1.5
    with pytest.raises(ValueError):
        validate_config(data)

"""
Step 4: Add automated tests
We will eventually add tests covering:
Test	                        Expected behaviour
Default configuration	        Loads config/config.yaml
Alternative configuration	    Loads the supplied path
Missing configuration	        Raises FileNotFoundError
Directory instead of file	    Raises IsADirectoryError
Invalid configuration	        Raises ValueError
Invalid path argument	        Raises TypeError
"""
