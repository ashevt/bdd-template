Feature: Hear a clap return

  @covers_E1
  Scenario: Sound travels to the wall and back
    Given a fresh lesson
    When I clap 170 metres from the wall
    Then the reported delay is 1 second
    And the only new event is an echo at 170 metres after 1 second

  @covers_E2
  Scenario Outline: Reject an impossible distance
    Given a previous echo at 170 metres after 1 second
    When I clap <metres> metres from the wall
    Then the lesson tells me "Move away from the wall"
    And the history is unchanged

    Examples:
      | metres |
      | 0      |
      | -10    |

  @covers_E3
  Scenario: Return to the last experiment
    Given a previous echo at 170 metres after 1 second
    And a previous echo at 340 metres after 2 seconds
    When I reopen the lesson
    Then I see the experiment at 340 metres with a delay of 2 seconds
    And the history is unchanged
