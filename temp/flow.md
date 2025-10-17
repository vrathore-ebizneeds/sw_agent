User
------------------------------------
    Output: Instructions for manager
    Output to: Manager

Manager 
--------------------
    Input from: User
    Input type: User request
    Action: Based on user request create slices, these slices will represent based on user request developer steps
    Output type: Individual slices
    Output to: Code developer + Tester

Code developer
-----------------------
    Input from: Manager
    Input type: Individual slices
    Action: Based on the individual slices provided by the manager write code
    Output type: Code per slice
    Output to: QA

Tester
------------------------
    Input from: Manager
    Input type: individual slices
    Action: based on the individual slices write test cases for which we need to write test code
    Output type: Test cases 
    Output to: Test developer

Test developer
----------------------
    Input from: Tester
    Input type: test cases 
    Action: based on the individual test cases received from tester write test codes for each test case
    Output type: test code
    Output to: QA

Quality Assurance
-----------------------------------------------
    Input from: Test developer + Code developer
    Input type: Test code + Developer code
    Action: run the test code on the original code written by the code developer and generate a test report
    Output type: Test report 
    Output to: Code developer

==========================================================================================================================================

Flow diagram:

                  -> Code developer -> Quality Assurance -> Code developer ----------------------> (if all cases passed)                ->
 User -> Manager                                                                                                        -> Manage (slice2)
                  ->     Tester     ->  Test developer   -> Quality Assurance -> Code developer -> (if all cases passed)                ->