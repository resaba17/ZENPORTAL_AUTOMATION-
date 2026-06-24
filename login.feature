Feature: Zen Portal Login 
Scenario: Successful Login
    Given User launches Zen Portal
    When User enters valid username and password
    And User clicks login button
    Then User should login successfully 

Scenario: Invalid Login 
    Given User launches Zen Portal 
    When User enters invalid username and password 
    And User clicks login button 
    Then Login should fail 