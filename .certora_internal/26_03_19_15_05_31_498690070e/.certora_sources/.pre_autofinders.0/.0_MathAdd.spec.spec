methods {
    function add(uint256 x, uint256 y) external returns (uint256) envfree;
}

rule check_add_should_return_true(uint x, uint y){
    //action
    uint256 z = add@withrevert(x, y);

    //assert
    assert(z == x + y);
}

rule check_add_should_revert(uint x, uint y){
    //pre requirement
    require(x + y > max_uint256);

    //action
    add@withrevert(x ,y);

    //assert
    assert lastReverted;
}

rule check_add_should_not_revert(uint x, uint y){
    //pre requirement
    require(x + y <= max_uint256);

    //action
    add@withrevert(x ,y);

    //assert
    assert lastReverted;
}