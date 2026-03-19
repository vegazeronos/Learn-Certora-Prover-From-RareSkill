methods{
    function eqn(uint256 x, uint256 y) external returns (bool) envfree;
}

rule check_equation_should_equal{
    //pre cond
    
    //action
    eqn(x, y);

    //post expectation
    satisfy true;
}