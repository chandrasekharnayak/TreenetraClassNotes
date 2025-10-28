*** Settings ****
Library     Math.py


*** Test Cases ***
Addition Test
    ${result}=   Add 10  5
    Should Be Equal As Numbers  ${result}   15

Substraction Test
    ${result}=  Sub 10  5
    Should Be Equal As Numbers  ${result}   5

Muliplication Test
    ${result}=  Mul 4   5
    Should Be Equal As Numbers  ${result}   20

Division Test
    ${result}=  Div 10  2
    Should Be Equal As Numbers  ${result}   5.0

Division By Zero Test
    ${result}=  Div 10 0
    Should Be Equal As Numbers  ${result}   Error