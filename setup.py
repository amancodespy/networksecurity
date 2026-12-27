
from setuptools import find_packages, setup
from typing import List

def get_requirements()->List[str]:
    """
    this function will return the list of requirements
    """
    requirement_list:list[str]=[]
    try:
        with open("requirements.txt","r") as file:
            #read lines from the file
            lines=file.readlines()
            ## process each line
            for line in lines:
                requirement=line.strip()
                ## ignore empty lines and -e.
                if requirement and requirement!= '-e .':
                    requirement_list.append(requirement)
    except FileNotFoundError:
        print("requirements.txt file not found")
        
    return requirement_list

setup(
    name="networksecurity",
    version="0.0.1",
    author="Aman Gupta",
    author_email="amankgupta10@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
    
)