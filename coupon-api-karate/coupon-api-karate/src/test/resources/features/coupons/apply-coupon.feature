@coupon
Feature: Coupon API - Apply coupon

  Background:
    * url baseUrl
    * def carts = read('classpath:data/carts.json')

  @smoke @regression @TEST_QA-101
  Scenario: TC-001 Apply a valid coupon
    Given path 'coupons', 'SUMMER2026', 'apply'
    And request carts.total100
    When method post
    Then status 200
    And match response == { applied: true, discount: 10, finalAmount: 90 }

  @negative @regression @TEST_QA-102
  Scenario: TC-002 Reject an expired coupon
    Given path 'coupons', 'EXPIRED2026', 'apply'
    And request carts.total100
    When method post
    Then status 400
    And match response == { applied: false, errorCode: 'COUPON_EXPIRED' }

  @negative @regression @TEST_QA-103
  Scenario: TC-003 Reject a cart below the minimum
    Given path 'coupons', 'SUMMER2026', 'apply'
    And request carts.total49_99
    When method post
    Then status 400
    And match response == { applied: false, errorCode: 'COUPON_MIN_NOT_MET' }

  @regression @TEST_QA-104
  Scenario: TC-004 Accept a cart at the minimum
    Given path 'coupons', 'SUMMER2026', 'apply'
    And request carts.total50
    When method post
    Then status 200
    And match response == { applied: true, discount: 5, finalAmount: 45 }
