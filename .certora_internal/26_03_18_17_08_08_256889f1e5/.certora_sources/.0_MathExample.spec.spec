methods{
    function eqn(uint256 x, uint256 y) external returns (bool) envfree;
}

rule check_equation_should_equal{
    //pre cond
    uint256 x;
    uint256 y;

    // action
    // eqn(x, y);

    //post expectation
    satisfy eqn(x, y) == true;
}

rule check_equation_should_equal_with_assert{
    //pre cond
    uint256 x;
    uint256 y;
    require x == 2;
    require y == 6;

    // action
    // eqn(x, y);

    //post expectation
    assert(eqn(x, y) == true);
}