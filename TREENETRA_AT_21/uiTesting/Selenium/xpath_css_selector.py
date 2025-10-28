'''
CSS selector :- is a patterb used to select HTML elements for syling(css)) purpoise.
forward is possiable, backwrding is not possiable

types of css selector
    1.Universal selector  :- *

    2.Type selector (Element selector)
        syntax
            tagname[attributes='value']
            input[type='text']

    3. Class selector :- . and class name

    4.id selector :- # with id name


pros :-
faster than xpath (native browser support)
Can handel most common selection needs


cons:-
    limited for traversing up the dom
    Can not handel some adbanced or complex DOM
    its not support indexing
    its not support parent and child and siblling realtionship




Xpath :-(XML Path language) is a query langyage for selecting nodes from XML/HTML documents. Used hecavily in selenium and other automation tools.


types

    1.Absolute xpath:- static xpath
    2.Relatable xpath :- Dynamix Xpath


nodes :-
// :- main nodes or parent nodes
/  :- relative nodes or chid nodes


Syntax
//tagname[@attribute ='value']
//div[@class='_6i1qKy']
(//div[@class='_6i1qKy'])[1]

operator
    and:- //div[@class='ewzVkT _3DvUAf' and @title='Apple']
     , or

function
    text():- (Full match)//tagname[text()='value']
    //div[text()='Apple']

    contains():-(Partial match) //tagname[contains(@tagname,'value')
    //div[contains(text(),'Ap')]

    normalize-space():-it will remove unessary white space between chars.
    //tagname[normalize-space(text()='value')
    //li[normalize-space(text()='8 GB RAM | 128 GB ROM')]

    starts-with():-
    //tagname[starts-with(attribute,'value')]
    //div[starts-with(text(),'GST')]

    ends-with():-

    last()

Relative Xpath :- relationship

1.Child axis (/ or no axis)
2.Descendant Axis (//)
3.Parent axis (/..) :-select the parent of the current node

 child to parent eg:- //div[@class='XqNaEv']/..

4Ancestor axis(ancestor::)
 :-Selects all ancestors (parent,grandparent, etc..) of the current node.
    //div[@class='XqNaEv']/../ancestor::div

5. Sibling
    a. following-sibling:- selects sibling that apper after the current node at the same level.
        //tagname[]/following-sibling::tagname

        //input[@type='checkbox']/following-sibling::div[last()][text()='Apple']

    b. preceding-sibling:-Selects siblling that apper before the current node at the same level.
        //tagname[]/preceding-sibling::tagname

        //div[text()='Apple']/preceding-sibling::div


'''



