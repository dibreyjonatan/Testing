# Testing
The goal of this repo is to provide a guide on how to test C, C++ and Python code.

### Run Pytest 
cmd : pytest -vv 

## How to Run Pytest and Coverage 
#### Step 1- Installing gcovr 
 > pip install gcovr 
#### Step 2- Produce *.gcno files  
To have coverage data, we need to produce the linker file with coverage informations.
for that we have to use the CFLAGS *-fprofile-arcs* and *-ftest-coverage*.

> gcc -shared -o share/common.so -fprofile-arcs -ftest-coverage *.c

#### Step 3 - Run tests
> cd tests 

> pytest -vv

Running this command will produce *.gcda files.
#### Step 4 - Obtain coverage report 
> mkdir ../coverage 

> gcovr --root .. --txt-summary --html-details ../coverage/index.html 
### Result
![coverage_report](docs/coverage_report.png)

### Useful links
- Running C unit tests using Pytest 
 link https://p403n1x87.github.io/running-c-unit-tests-with-pytest.html  
- Call Python Code in C 
link : https://www.askpython.com/python/examples/calling-python-scripts-from-c 
