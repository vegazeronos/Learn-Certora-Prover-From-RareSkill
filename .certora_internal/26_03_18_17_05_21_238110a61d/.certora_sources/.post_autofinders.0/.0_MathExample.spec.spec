methods{
    function eqn(uint256 x, uint256 y) external returns (bool) envfree;
}

rule check_equation_should_equal{
    //pre cond
    uint256 x;
    uint256 y;

    //action
    // eqn(x, y);

    //post expectation
    satisfy eqn(x, y) == true;
}