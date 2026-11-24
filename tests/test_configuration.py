from src.configuration import load_config, validate_config
import pytest 
import yaml
from pathlib import Path 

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
    assert data['project']['name'] == "student_online_retail_analysis"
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
    file_path = Path('config/config.yaml')
    data  =  load_config(file_path)
    assert isinstance(data, dict)
    assert data['project']['name'] == "student_online_retail_analysis"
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
        'project':'student_online_retail_analysis',
        'dataset':{},
        'paths':{},
        'execution':{}
    }
    with pytest.raises(ValueError):
        validate_config(misconfigured_required_section)

def test_validate_config_missing_project_field():
    """
    Test that validate_configg raises ValueError
    when a required project field is not found.

    Expected
    --------
        - Raises ValueError when a required project field is not found.
    """
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
    data['execution'].pop('overwrite_outputs')
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_accepts_valid_config():
    """
    Test that validate raises only when config is invalid.

    Expected
    --------
        - Raises ValueError when the config is not valid 
    """
    data   = load_config('config/config.yaml')
    validate_config(data)

def test_validate_config_empty_project_name():
    """
    Test that validate raises raises ValueError
    when project name is empty string. 

    Expected
    --------
        - Raises ValueError when the config project name is empty string.
    """
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml')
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
    data = load_config('config/config.yaml') 
    data['project']['version'] = 123
    with pytest.raises(ValueError):
        validate_config(data)

def test_validate_config_accepts_different_project_version():
    data = load_config('config/config.yaml')
    data['project']['version'] = "2.0.0"
    validate_config(data)


